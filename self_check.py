import app
import evaluate

assert round(app.cosine_similarity([1.0, 0.0], [1.0, 0.0]), 5) == 1.0
assert app.semantic_status() in {"pretrained embedding + rule-based evidence", "rule-based fallback"}
assert app.safe_report_stem("CV kandidat (final).pdf") == "CV-kandidat-final"

# Keep rule-based checks deterministic when pretrained weights are installed.
app.load_semantic_model = lambda: None
result = app.score_cv(app.SAMPLE_TEXT, "Frontend Developer", "Mahasiswa / Fresh Graduate")
assert result["score"] == 50
assert result["matched"] == ["HTML", "CSS", "JavaScript"]
assert "React" in result["gaps"]
assert app.find_skills("SQL, Python, and Docker") == ["SQL", "Python", "Docker"]
assert evaluate.parse_gemini_review('{"recommendation":[{"cv_id":"cv-01","category":"prioritas_utama","reason":"Bukti skill lengkap."}]}')["recommendation"][0]["cv_id"] == "cv-01"
assert evaluate.parse_gemini_review('```json\n{"recommendation":[]}\n```') == {"recommendation": []}

custom_roles = {**app.DEFAULT_ROLE_DATA, "QA Engineer": {"category": "Quality", "levels": ["Junior"], "skills": ["Python", "Playwright"]}}
custom = app.score_cv("Python Playwright", "QA Engineer", "Junior", "custom.txt", custom_roles)
assert custom["matched"] == ["Python", "Playwright"]
assert custom["score"] == 100

low = app.score_cv("HTML", "Frontend Developer", "Junior", "low.txt")
high = app.score_cv("HTML CSS JavaScript React Testing Accessibility", "Frontend Developer", "Junior", "high.txt")
assert [item["source_name"] for item in app.ranking([low, high])] == ["high.txt", "low.txt"]
tie_a = app.score_cv("HTML", "Frontend Developer", "Junior", "a.txt")
tie_b = app.score_cv("HTML", "Frontend Developer", "Junior", "b.txt")
assert [item["source_name"] for item in app.ranking([tie_b, tie_a])] == ["a.txt", "b.txt"]
print("self-check passed")
