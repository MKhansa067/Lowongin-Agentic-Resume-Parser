from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

import pandas as pd
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score

import app

MODEL_NAME = app.SEMANTIC_MODEL_NAME
SEMANTIC_THRESHOLD = app.SEMANTIC_THRESHOLD


def aliases_for(role: str) -> dict[str, str]:
    aliases = dict(app.ALIASES)
    aliases.update({skill.casefold(): skill for skill in app.DEFAULT_ROLE_DATA[role]["skills"]})
    return aliases


def rule_prediction(text: str, skill: str, role: str) -> int:
    aliases = aliases_for(role)
    return int(any(label == skill and re.search(rf"(?<!\w){re.escape(alias.casefold())}(?!\w)", text.casefold()) for alias, label in aliases.items()))


def semantic_predictions(cvs: pd.DataFrame, labels: pd.DataFrame) -> pd.DataFrame:
    model = app.load_semantic_model()
    if model is None:
        raise RuntimeError("Pretrained model tidak tersedia. Instal sentence-transformers dan akses jaringan model.")
    rows: list[dict[str, Any]] = []
    for cv in cvs.to_dict("records"):
        subset = labels[labels.cv_id == cv["cv_id"]]
        skills = subset.skill.tolist()
        embeddings = model.encode([cv["cv_text"], *skills], normalize_embeddings=True)
        similarities = model.similarity(embeddings[:1], embeddings[1:])[0]
        for skill, similarity in zip(skills, similarities):
            score = round(float(similarity), 4)
            gold = int(subset[subset.skill == skill].iloc[0].gold_label)
            rows.append({"cv_id": cv["cv_id"], "role": cv["role"], "skill": skill, "gold_label": gold, "rule_prediction": rule_prediction(cv["cv_text"], skill, cv["role"]), "semantic_score": score, "semantic_prediction": int(score >= SEMANTIC_THRESHOLD)})
    result = pd.DataFrame(rows)
    result["hybrid_prediction"] = ((result.rule_prediction == 1) | (result.semantic_prediction == 1)).astype(int)
    result["prediction_source"] = result.apply(lambda row: "rule" if row.rule_prediction else ("semantic" if row.semantic_prediction else "none"), axis=1)
    return result


def metric_row(name: str, frame: pd.DataFrame, column: str) -> dict[str, Any]:
    y_true, y_pred = frame.gold_label, frame[column]
    return {"method": name, "precision_micro": precision_score(y_true, y_pred, average="micro", zero_division=0), "recall_micro": recall_score(y_true, y_pred, average="micro", zero_division=0), "f1_micro": f1_score(y_true, y_pred, average="micro", zero_division=0), "confusion_matrix": confusion_matrix(y_true, y_pred, labels=[0, 1]).tolist()}


def make_ranking(predictions: pd.DataFrame, cvs: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for cv_id, group in predictions.groupby("cv_id", sort=False):
        matched = group.loc[group.hybrid_prediction == 1, "skill"].tolist()
        gaps = group.loc[group.hybrid_prediction == 0, "skill"].tolist()
        rows.append({"cv_id": cv_id, "role": group.role.iloc[0], "score": round(100 * len(matched) / len(group)) if len(group) else 0, "matched_skills": ", ".join(matched), "skill_gaps": ", ".join(gaps), "semantic_mean": round(float(group.semantic_score.mean()), 4)})
    return pd.DataFrame(rows).merge(cvs[["cv_id"]], on="cv_id").sort_values(["score", "semantic_mean", "cv_id"], ascending=[False, False, True], ignore_index=True).assign(rank=lambda frame: range(1, len(frame) + 1))


def run_evaluation(cvs_path: str = "data/synthetic_cvs.csv", labels_path: str = "data/evaluation_samples.csv", limit: int = 10, output_dir: str = "assets/evaluation") -> dict[str, pd.DataFrame]:
    cvs = pd.read_csv(cvs_path).drop_duplicates("cv_id").head(limit).copy()
    labels = pd.read_csv(labels_path)
    labels = labels[labels.cv_id.isin(cvs.cv_id)].copy()
    predictions = semantic_predictions(cvs, labels)
    metrics = pd.DataFrame([metric_row("rule-based", predictions, "rule_prediction"), metric_row("semantic", predictions, "semantic_prediction"), metric_row("hybrid", predictions, "hybrid_prediction")])
    ranking = make_ranking(predictions, cvs)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    predictions.to_csv(output / "predictions.csv", index=False)
    metrics.drop(columns="confusion_matrix").to_csv(output / "metrics.csv", index=False)
    ranking.to_csv(output / "ranking_10_cv.csv", index=False)
    (output / "confusion_matrices.json").write_text(json.dumps({row["method"]: row["confusion_matrix"] for row in metrics.to_dict("records")}, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"predictions": predictions, "metrics": metrics, "ranking": ranking}


def build_reviewer_prompt(ranking: pd.DataFrame, predictions: pd.DataFrame, role: str) -> str:
    candidates = []
    for row in ranking.to_dict("records"):
        evidence = predictions[(predictions.cv_id == row["cv_id"]) & (predictions.hybrid_prediction == 1)]["skill"].tolist()
        candidates.append({"cv_id": row["cv_id"], "score": row["score"], "matched_skills": evidence, "skill_gaps": row["skill_gaps"].split(", ") if row["skill_gaps"] else []})
    return json.dumps({"role_target": role, "candidates": candidates, "instruction": "Return JSON only. Categories: prioritas_utama, layak_dipertimbangkan, perlu_review_manusia, belum_cocok. Use only supplied evidence. Never use sensitive attributes. This is recommendation, not hiring decision."}, ensure_ascii=False, indent=2)


REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "recommendation": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "cv_id": {"type": "string"},
                    "category": {"type": "string", "enum": ["prioritas_utama", "layak_dipertimbangkan", "perlu_review_manusia", "belum_cocok"]},
                    "reason": {"type": "string"},
                },
                "required": ["cv_id", "category", "reason"],
            },
        },
    },
    "required": ["recommendation"],
}


def parse_gemini_review(text: str) -> dict[str, Any]:
    """Parse JSON response, including markdown-fenced JSON from older models."""
    cleaned = text.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", cleaned, flags=re.IGNORECASE | re.DOTALL)
    if fenced:
        cleaned = fenced.group(1)
    try:
        result = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise ValueError("Output Gemini bukan JSON valid.") from exc
    if not isinstance(result, dict) or not isinstance(result.get("recommendation"), list):
        raise ValueError("Output Gemini tidak sesuai schema recommendation.")
    for item in result["recommendation"]:
        if not isinstance(item, dict) or not {"cv_id", "category", "reason"}.issubset(item):
            raise ValueError("Item recommendation Gemini tidak sesuai schema.")
    return result


def review_with_gemini(prompt: str) -> dict[str, Any]:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY belum tersedia; reviewer Gemini dilewati.")
    from google import genai
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=prompt,
        config={"response_mime_type": "application/json", "response_schema": REVIEW_SCHEMA},
    )
    return parse_gemini_review(response.text or "")



if __name__ == "__main__":
    result = run_evaluation()
    print(result["metrics"].to_string(index=False))
    print(result["ranking"].to_string(index=False))
    print("Gemini reviewer: panggil review_with_gemini() setelah hasil lokal diperiksa.")

# ponytail: evaluator fokus skill labels; keputusan hiring tetap review manusia dan dataset keputusan terpisah.
