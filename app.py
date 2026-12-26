from __future__ import annotations

import io
import re
from datetime import datetime
from typing import Any

import streamlit as st

SEMANTIC_MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
SEMANTIC_THRESHOLD = 0.42


@st.cache_resource(show_spinner=False)
def load_semantic_model() -> Any:
    """Load pretrained model only when installed and first semantic analysis runs."""
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        return None
    try:
        return SentenceTransformer(SEMANTIC_MODEL_NAME)
    except Exception:
        return None


def cosine_similarity(left: list[float], right: list[float]) -> float:
    dot = sum(a * b for a, b in zip(left, right))
    left_norm = sum(value * value for value in left) ** 0.5
    right_norm = sum(value * value for value in right) ** 0.5
    return dot / (left_norm * right_norm) if left_norm and right_norm else 0.0


def semantic_skill_scores(text: str, skills: list[str]) -> dict[str, float]:
    model = load_semantic_model()
    if model is None:
        return {}
    try:
        embeddings = model.encode([text, *skills], normalize_embeddings=True)
        similarities = model.similarity(embeddings[:1], embeddings[1:])[0]
        return {skill: round(float(similarities[index]), 4) for index, skill in enumerate(skills)}
    except Exception:
        return {}


def semantic_status() -> str:
    return "pretrained embedding + rule-based evidence" if load_semantic_model() is not None else "rule-based fallback"


def safe_report_stem(source_name: str) -> str:
    stem = source_name.rsplit(".", 1)[0]
    return re.sub(r"[^A-Za-z0-9_-]+", "-", stem).strip("-") or "cv"


st.set_page_config(page_title="Lowongin — NLP CV Agent", page_icon=":material/work:", layout="wide")
PRIMARY, MATCH, GAP, BG, TEXT = "#1F108E", "#006A61", "#904D00", "#F8F9FF", "#0B1C30"
DEFAULT_ROLE_DATA: dict[str, dict[str, Any]] = {
    "Frontend Developer": {"category": "Frontend", "levels": ["Mahasiswa / Fresh Graduate", "Magang (Intern)", "Junior (1–2 tahun)"], "skills": ["HTML", "CSS", "JavaScript", "React", "Testing", "Accessibility"]},
    "UI/UX Designer": {"category": "UI/UX", "levels": ["Mahasiswa / Fresh Graduate", "Magang (Intern)", "Junior (1–2 tahun)"], "skills": ["Figma", "Wireframing", "Prototyping", "User Research", "Usability Testing"]},
    "Data Analyst": {"category": "Data", "levels": ["Mahasiswa / Fresh Graduate", "Magang (Intern)", "Junior (1–2 tahun)"], "skills": ["Excel", "SQL", "Python", "Statistics", "Data Visualization", "Tableau"]},
    "Backend Developer": {"category": "Backend", "levels": ["Mahasiswa / Fresh Graduate", "Magang (Intern)", "Junior (1–2 tahun)"], "skills": ["Python", "SQL", "REST API", "Git", "Testing", "Docker"]},
}
ALIASES = {"html": "HTML", "html5": "HTML", "css": "CSS", "css3": "CSS", "javascript": "JavaScript", "js": "JavaScript", "react": "React", "testing": "Testing", "unit test": "Testing", "unit testing": "Testing", "accessibility": "Accessibility", "a11y": "Accessibility", "figma": "Figma", "wireframing": "Wireframing", "wireframe": "Wireframing", "prototyping": "Prototyping", "prototype": "Prototyping", "user research": "User Research", "usability testing": "Usability Testing", "excel": "Excel", "sql": "SQL", "python": "Python", "statistics": "Statistics", "statistik": "Statistics", "data visualization": "Data Visualization", "tableau": "Tableau", "rest api": "REST API", "api": "REST API", "git": "Git", "docker": "Docker"}
SAMPLE_TEXT = "Raka Pratama\nMahasiswa Informatika\n\nMembangun landing page responsif menggunakan HTML5 dan CSS Flexbox/Grid. Merancang prototipe UI di Figma dan validasi form dengan JavaScript."
MAX_BATCH_FILES = 10


def init_state() -> None:
    defaults = {"cv_text": "", "cv_name": "", "source": "", "result": None, "results": [], "history": [], "custom_roles": {}, "selected_role": "Frontend Developer", "selected_level": "Mahasiswa / Fresh Graduate"}
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def get_roles() -> dict[str, dict[str, Any]]:
    return {**DEFAULT_ROLE_DATA, **st.session_state.custom_roles}


def inject_css() -> None:
    st.markdown(f"""<style>
    @import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=Red+Hat+Mono:wght@500;700&family=Wix+Madefor+Display:wght@600;700&display=swap');
    :root {{ --primary:{PRIMARY}; --match:{MATCH}; --gap:{GAP}; --bg:{BG}; --text:{TEXT}; }}
    .stApp {{ background:var(--bg); color:var(--text); }} h1,h2,h3 {{ font-family:'Wix Madefor Display',sans-serif; color:var(--text); }}
    p,label,.stMarkdown,.stCaption {{ font-family:'Instrument Sans',sans-serif; }} [data-testid="stSidebar"] {{ background:#F3F6FC; border-right:1px solid #C8C4D5; }}
    [data-testid="stMetricValue"] {{ font-family:'Red Hat Mono',monospace; }} .brand strong {{ font:700 24px 'Wix Madefor Display'; color:var(--primary); }}
    .brand span {{ display:block; color:#777584; font:500 12px 'Instrument Sans'; }} .privacy {{ padding:12px; border:1px solid #C8C4D5; border-radius:8px; background:#F8F9FF; color:#4B5563; font-size:13px; }}
    .match {{ color:#005049; background:#E6F7F5; padding:4px 10px; border-radius:999px; font-weight:600; }} .gap {{ color:#6E3900; background:#FFF4E8; padding:4px 10px; border-radius:999px; font-weight:600; }}
    </style>""", unsafe_allow_html=True)


def normalize_text(text: str) -> str:
    return re.sub(r"[ \t]+", " ", text.replace("\x00", "")).strip()


def extract_pdf(data: bytes) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("Pembaca PDF belum tersedia. Jalankan `pip install -r requirements.txt`.") from exc
    try:
        reader = PdfReader(io.BytesIO(data))
        if reader.is_encrypted:
            raise RuntimeError("PDF terkunci. Unggah PDF lain atau tempel teks CV manual.")
        return normalize_text("\n".join(page.extract_text() or "" for page in reader.pages))
    except RuntimeError:
        raise
    except Exception as exc:
        raise RuntimeError("PDF gagal dibaca. Coba unggah ulang atau tempel teks CV manual.") from exc


def extract_image(data: bytes) -> str:
    try:
        from PIL import Image
        import pytesseract
    except ImportError as exc:
        raise RuntimeError("OCR belum tersedia. Instal Pillow, pytesseract, dan Tesseract, atau tempel teks CV manual.") from exc
    try:
        return normalize_text(pytesseract.image_to_string(Image.open(io.BytesIO(data))))
    except Exception as exc:
        raise RuntimeError("Gambar gagal diproses OCR. Coba gambar lebih jelas atau tempel teks CV manual.") from exc


def extract_upload(uploaded: Any) -> str:
    data = uploaded.getvalue()
    if not data:
        raise RuntimeError("File kosong. Pilih file lain.")
    if len(data) > 5 * 1024 * 1024:
        raise RuntimeError("Ukuran file melebihi batas 5 MB.")
    suffix = uploaded.name.lower().rsplit(".", 1)[-1] if "." in uploaded.name else ""
    if suffix == "pdf": text = extract_pdf(data)
    elif suffix in {"png", "jpg", "jpeg"}: text = extract_image(data)
    else: raise RuntimeError("Format tidak didukung. Gunakan PDF, JPG, atau PNG.")
    if not text: raise RuntimeError("Teks CV kosong atau scan tidak terbaca. Tempel teks CV manual.")
    return text


def find_skills(text: str, aliases: dict[str, str] | None = None) -> list[str]:
    aliases = aliases or ALIASES
    lowered = text.casefold()
    found = {label for alias, label in aliases.items() if re.search(rf"(?<!\w){re.escape(alias.casefold())}(?!\w)", lowered)}
    return list(dict.fromkeys(label for label in aliases.values() if label in found))


def score_cv(text: str, role: str, level: str, source_name: str = "Teks CV", roles: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    if not text.strip():
        raise ValueError("Teks CV kosong.")
    roles = roles or DEFAULT_ROLE_DATA
    if role not in roles:
        raise ValueError("Role tidak ditemukan.")
    required = roles[role]["skills"]
    aliases = dict(ALIASES)
    aliases.update({skill.casefold(): skill for skill in required})
    detected = find_skills(text, aliases)
    semantic_scores = semantic_skill_scores(text, required)
    semantic_matched = [skill for skill, similarity in semantic_scores.items() if similarity >= SEMANTIC_THRESHOLD]
    matched = [skill for skill in required if skill in detected or skill in semantic_matched]
    gaps = [skill for skill in required if skill not in matched]
    keyword_score = len([skill for skill in required if skill in detected]) / len(required)
    semantic_score = sum(semantic_scores.get(skill, 0.0) for skill in required) / len(required) if semantic_scores else keyword_score
    score = round(((keyword_score * 0.7) + (semantic_score * 0.3)) * 100) if semantic_scores else round(keyword_score * 100)
    label = "Sangat cocok" if score >= 80 else "Cukup cocok" if score >= 50 else "Perlu dikembangkan"
    evidence = [{"skill": skill, "text": next((line.strip() for line in text.splitlines() if skill.casefold() in line.casefold()), f"{skill} cocok secara semantik; bukti eksplisit belum ditemukan.")} for skill in matched]
    return {"role": role, "level": level, "score": score, "label": label, "matched": matched, "gaps": gaps, "evidence": evidence, "semantic_scores": semantic_scores, "method": "pretrained embedding + rule-based evidence" if semantic_scores else "rule-based fallback", "source_name": source_name, "analyzed_at": datetime.now().strftime("%d %b %Y, %H:%M")}


def analyze_batch(uploads: list[Any], pasted: str, role: str, level: str, roles: dict[str, dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    results, errors = [], []
    sources = [("Teks CV", normalize_text(pasted))] if pasted.strip() else [(upload.name, None) for upload in uploads]
    with st.status("Menganalisis CV...", expanded=False) as status:
        for index, (source_name, text) in enumerate(sources, start=1):
            try:
                status.write(f"Memproses {index}/{len(sources)}: {source_name}")
                text = text if text is not None else extract_upload(next(upload for upload in uploads if upload.name == source_name))
                results.append(score_cv(text, role, level, source_name, roles))
            except (RuntimeError, ValueError) as exc:
                errors.append({"source_name": source_name, "error": str(exc)})
        status.update(label="Analisis selesai", state="complete")
    return results, errors


def ranking(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(results, key=lambda item: (-item["score"], -len(item["matched"]), item["source_name"].casefold()))


def save_results(results: list[dict[str, Any]], role: str, level: str) -> None:
    st.session_state.results = results
    st.session_state.result = results[0] if results else None
    st.session_state.selected_role, st.session_state.selected_level = role, level
    st.session_state.history[0:0] = [item.copy() for item in results]
    if results:
        st.session_state.cv_text = ""
        st.session_state.cv_name = results[0]["source_name"]
        st.session_state.source = results[0]["source_name"]


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown('<div class="brand"><strong>Lowongin</strong><span>NLP CV Agent</span></div>', unsafe_allow_html=True)
        st.caption("Analisis kesiapan CV berbasis bukti.")
        st.markdown('<div class="privacy">Privasi terjaga: teks CV hanya diproses di sesi ini dan tidak disimpan permanen.</div>', unsafe_allow_html=True)
        st.space("medium")
        st.caption("Sesi aktif")
        st.caption("Profil demo · Mahasiswa Informatika")


def render_score(result: dict[str, Any]) -> None:
    with st.container(border=True):
        left, right = st.columns([1, 2], vertical_alignment="center")
        with left:
            st.metric("Skor kecocokan", f"{result['score']}%")
            st.progress(result["score"] / 100, text=f"{result['label']} · {result['role']}")
            st.caption(result["source_name"])
            st.caption(result.get("method", "rule-based fallback"))
        with right:
            st.subheader(result["label"])
            st.write(f"Role target: **{result['role']}** · Level: **{result['level']}**")
            st.write(f"{len(result['matched'])} skill cocok terdeteksi, {len(result['gaps'])} skill perlu dikembangkan.")
            st.caption("Skor panduan persiapan diri, bukan keputusan atau jaminan perekrutan.")


def render_result(result: dict[str, Any], key_suffix: str = "") -> None:
    render_score(result)
    matched_col, gap_col = st.columns(2)
    with matched_col:
        with st.container(border=True):
            st.subheader("Skill yang cocok")
            content = " ".join(f'<span class="match">✓ {skill}</span>' for skill in result["matched"]) or "Belum ada skill role yang terdeteksi."
            st.markdown(content, unsafe_allow_html=True)
    with gap_col:
        with st.container(border=True):
            st.subheader("Skill yang perlu dikembangkan")
            content = " ".join(f'<span class="gap">↑ {skill}</span>' for skill in result["gaps"]) or "Tidak ada gap dari skill role saat ini."
            st.markdown(content, unsafe_allow_html=True)
    with st.container(border=True):
        st.subheader("Kenapa hasil ini?")
        for item in result["evidence"]:
            with st.expander(f"{item['skill']} disebut dalam CV"):
                st.write(f"Bukti CV: “{item['text']}”")
        if result["gaps"]:
            st.info("Prioritas belajar: " + ", ".join(result["gaps"][:3]) + ". Mulai dari satu mini-proyek dan bukti hasilnya di CV.", icon=":material/lightbulb:")
    st.download_button("Unduh ringkasan (.txt)", make_report(result), file_name=f"lowongin-{safe_report_stem(result['source_name'])}.txt", mime="text/plain", icon=":material/download:", key=f"download_{result['source_name']}_{key_suffix}")


def render_batch_results(results: list[dict[str, Any]]) -> None:
    ordered = ranking(results)
    st.subheader("Ranking kandidat")
    rows = [{"Peringkat": index, "File": item["source_name"], "Skor": f"{item['score']}%", "Skill cocok": len(item["matched"]), "Skill gap": len(item["gaps"]), "Status": item["label"]} for index, item in enumerate(ordered, start=1)]
    st.dataframe(rows, width="stretch", hide_index=True)
    best_score = ordered[0]["score"]
    best = [item["source_name"] for item in ordered if item["score"] == best_score]
    st.success(f"Kandidat terbaik: {', '.join(best)} · {best_score}%", icon=":material/emoji_events:")
    for index, item in enumerate(ordered):
        with st.expander(f"{index + 1}. {item['source_name']} · {item['score']}% · {item['label']}"):
            render_result(item, str(index))



def make_report(result: dict[str, Any]) -> str:
    return "\n".join(["LOWONGIN — RINGKASAN ANALISIS CV", "", f"Role: {result['role']}", f"Level: {result['level']}", f"Skor: {result['score']}% ({result['label']})", f"Sumber: {result['source_name']}", f"Waktu: {result['analyzed_at']}", f"Metode: {result.get('method', 'rule-based fallback')}", "", "Skill cocok:", *(f"- {skill}" for skill in result["matched"]), "", "Skill gap:", *(f"- {skill}" for skill in result["gaps"]), "", "Bukti CV:", *(f"- {item['skill']}: {item['text']}" for item in result["evidence"]), "", "Catatan: Hasil ini panduan persiapan diri, bukan keputusan atau jaminan perekrutan."])


def page_summary() -> None:
    st.title("Halo, siap cari peluang yang cocok?")
    st.caption("Unggah sampai 10 CV untuk melihat ranking kecocokan skill dengan role target.")
    if not st.session_state.results: st.info("Belum ada CV dianalisis. Unggah file atau tempel teks, pilih role, lalu mulai analisis.", icon=":material/info:")
    roles = get_roles()
    upload_col, target_col = st.columns([7, 5])
    with upload_col:
        with st.container(border=True):
            st.subheader("Unggah CV kamu")
            file_tab, text_tab = st.tabs(["Pilih file", "Tempel teks CV"])
            with file_tab:
                uploaded = st.file_uploader("Berkas CV", type=["pdf", "png", "jpg", "jpeg"], accept_multiple_files=True, help="PDF, JPG, PNG · Maksimal 5 MB per file · Maksimal 10 file", label_visibility="collapsed")
                if uploaded: st.caption(f"{len(uploaded)} file dipilih")
            with text_tab:
                pasted = st.text_area("Isi teks CV", value=st.session_state.cv_text if st.session_state.source == "Teks CV" else "", height=180, placeholder="Salin pengalaman proyek, organisasi, dan skill dari CV kamu...", label_visibility="collapsed")
    with target_col:
        with st.container(border=True):
            st.subheader("Target role & level")
            role_names = list(roles)
            role = st.selectbox("Cari role target", role_names, index=role_names.index(st.session_state.selected_role) if st.session_state.selected_role in role_names else 0)
            levels = roles[role]["levels"]
            level = st.selectbox("Tingkat pengalaman", levels, index=levels.index(st.session_state.selected_level) if st.session_state.selected_level in levels else 0)
            st.caption(f"Kategori: {roles[role]['category']} · Skill wajib: {len(roles[role]['skills'])}")
            if st.button("Mulai analisis", type="primary", width="stretch", icon=":material/play_arrow:"):
                if len(uploaded) > MAX_BATCH_FILES:
                    st.error(f"Maksimal {MAX_BATCH_FILES} file per batch.", icon=":material/error:")
                elif not pasted.strip() and not uploaded:
                    st.error("CV belum tersedia. Unggah file atau tempel teks CV.", icon=":material/error:")
                else:
                    results, errors = analyze_batch(uploaded, pasted, role, level, roles)
                    save_results(results, role, level)
                    for item in errors: st.error(f"{item['source_name']}: {item['error']}", icon=":material/error:")
    if st.session_state.results:
        render_batch_results(st.session_state.results)


def page_analysis(summary_page: Any) -> None:
    st.title("Analisis CV")
    st.caption("Hasil analisis sesi aktif.")
    if st.session_state.results: render_batch_results(st.session_state.results)
    else:
        st.info("Belum ada hasil. Buka Ringkasan untuk memasukkan CV.", icon=":material/upload_file:")
        if st.button("Ke Ringkasan", type="primary"): st.switch_page(summary_page)




def page_roles(summary_page: Any) -> None:
    st.title("Jelajahi Role")
    st.caption("Pilih role bawaan atau buat role custom untuk sesi ini.")
    roles_data = get_roles()
    with st.expander("Buat role custom"):
        custom_name = st.text_input("Nama role", key="custom_role_name")
        custom_category = st.text_input("Kategori", value="Custom", key="custom_role_category")
        custom_levels = st.text_input("Level, pisahkan koma", value="Mahasiswa / Fresh Graduate", key="custom_role_levels")
        custom_skills = st.text_input("Skill wajib, pisahkan koma", key="custom_role_skills")
        if st.button("Simpan role custom", type="primary"):
            name = custom_name.strip()
            levels = list(dict.fromkeys(item.strip() for item in custom_levels.split(",") if item.strip()))
            skills = list(dict.fromkeys(item.strip() for item in custom_skills.split(",") if item.strip()))
            if not name: st.error("Nama role wajib diisi.")
            elif name in get_roles(): st.error("Nama role sudah digunakan.")
            elif not skills: st.error("Minimal satu skill wajib diisi.")
            else:
                st.session_state.custom_roles[name] = {"category": custom_category.strip() or "Custom", "levels": levels or ["Mahasiswa / Fresh Graduate"], "skills": skills, "custom": True}
                st.success("Role custom tersimpan.")
                st.rerun()
    query = st.text_input("Cari role...", placeholder="Contoh: frontend")
    categories = ["Semua"] + sorted({data["category"] for data in roles_data.values()})
    category = st.pills("Kategori", categories, default="Semua")
    roles = [name for name, data in roles_data.items() if (not query or query.casefold() in name.casefold()) and (category == "Semua" or data["category"] == category)]
    if not roles: st.warning("Role tidak ditemukan. Ubah kata pencarian atau kategori.")
    for index in range(0, len(roles), 2):
        cols = st.columns(2)
        for col, role in zip(cols, roles[index:index + 2]):
            with col:
                with st.container(border=True):
                    st.subheader(role)
                    st.caption(f"{roles_data[role]['category']} · {len(roles_data[role]['skills'])} skill wajib")
                    st.write(", ".join(roles_data[role]["skills"]))
                    if st.button("Analisis dengan role ini", key=f"role_{role}", icon=":material/arrow_forward:"):
                        st.session_state.selected_role = role
                        st.switch_page(summary_page)
                    if roles_data[role].get("custom") and st.button("Hapus role custom", key=f"delete_role_{role}"):
                        del st.session_state.custom_roles[role]
                        st.rerun()


def page_history(analysis_page: Any) -> None:
    st.title("Riwayat Analisis")
    st.caption("Riwayat hanya tersimpan selama sesi browser aktif.")
    history = st.session_state.history
    if not history:
        st.info("Belum ada riwayat analisis.", icon=":material/history:")
        return
    if st.button("Hapus semua riwayat", type="secondary", icon=":material/delete:"):
        st.session_state.history = []
        st.session_state.results = []
        st.session_state.result = None
        st.rerun()
    rows = [{"Waktu": item["analyzed_at"], "File": item["source_name"], "Role": item["role"], "Level": item["level"], "Skor": f"{item['score']}%", "Status": item["label"]} for item in history]
    st.dataframe(rows, width="stretch", hide_index=True)
    for index, item in enumerate(history):
        with st.expander(f"{item['analyzed_at']} · {item['source_name']} · {item['score']}%"):
            st.write(f"{item['role']} · {item['label']}")
            if st.button("Lihat hasil", key=f"history_{index}"):
                st.session_state.results = [item]
                st.session_state.result = item
                st.switch_page(analysis_page)


def main() -> None:
    init_state()
    inject_css()
    render_sidebar()
    summary_page = st.Page(page_summary, title="Ringkasan", icon=":material/dashboard:", default=True)
    analysis_page = st.Page(lambda: page_analysis(summary_page), title="Analisis CV", icon=":material/document_scanner:", url_path="analisis-cv")
    roles_page = st.Page(lambda: page_roles(summary_page), title="Jelajahi Role", icon=":material/work_outline:", url_path="jelajahi-role")
    history_page = st.Page(lambda: page_history(analysis_page), title="Riwayat", icon=":material/history:", url_path="riwayat")
    pages = {"Workspace": [summary_page, analysis_page, roles_page, history_page]}
    st.navigation(pages).run()


if __name__ == "__main__":
    main()
