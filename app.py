import streamlit as st
import pandas as pd
import io

st.set_page_config(
    page_title="Internal Marks Calculator",
    page_icon="🎓",
    layout="wide"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

html, body, [class*="css"] { font-family: 'Syne', sans-serif; }

/* Hide default streamlit chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Page background */
.stApp { background: #0d0f14; color: #e8eaf0; }

/* Hero */
.hero-wrap {
    text-align: center;
    padding: 2rem 0 1.5rem;
}
.hero-badge {
    display: inline-block;
    background: rgba(79,142,247,0.12);
    border: 1px solid rgba(79,142,247,0.3);
    border-radius: 100px;
    padding: 4px 16px;
    font-size: 12px;
    color: #7eb8ff;
    font-family: 'DM Mono', monospace;
    margin-bottom: 1rem;
}
.hero-title {
    font-size: 38px;
    font-weight: 700;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #e8eaf0 0%, #8b90a8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    line-height: 1.2;
}
.hero-sub {
    color: #8b90a8;
    font-size: 15px;
    margin-bottom: 1.25rem;
}
.formula-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    justify-content: center;
    margin-bottom: 0.5rem;
}
.pill {
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    padding: 4px 12px;
    border-radius: 6px;
    border: 1px solid #363d56;
    background: #151820;
    color: #8b90a8;
}
.pill b { color: #7eb8ff; }

/* Subject card */
.scard {
    background: #151820;
    border: 1px solid #2a2f42;
    border-radius: 14px;
    padding: 0;
    margin-bottom: 20px;
    overflow: hidden;
}
.scard-header {
    background: #1c2030;
    border-bottom: 1px solid #2a2f42;
    padding: 12px 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.s-num {
    background: rgba(79,142,247,0.12);
    border: 1px solid rgba(79,142,247,0.25);
    border-radius: 7px;
    padding: 2px 10px;
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: #7eb8ff;
    font-weight: 600;
}
.mid-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #7eb8ff;
    margin-bottom: 10px;
    padding-bottom: 6px;
    border-bottom: 1px solid #2a2f42;
}
.comp-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 0;
    border-bottom: 1px solid #1c2030;
    font-size: 13px;
}
.comp-name { color: #8b90a8; font-family: 'DM Mono', monospace; }
.comp-hint { color: #565c78; font-size: 11px; }
.reduced-badge {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: #3ecf6e;
    font-weight: 500;
}
.result-strip {
    display: grid;
    grid-template-columns: 1fr 1fr 1.2fr;
    border-top: 1px solid #2a2f42;
}
.result-cell {
    padding: 14px 20px;
    text-align: center;
    border-right: 1px solid #2a2f42;
}
.result-cell:last-child { border-right: none; background: #1c2030; }
.result-label { font-size: 11px; color: #565c78; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 4px; }
.result-val { font-size: 22px; font-weight: 700; font-family: 'DM Mono', monospace; color: #e8eaf0; }
.result-cell:last-child .result-label { color: #7eb8ff; }
.result-cell:last-child .result-val { color: #7eb8ff; font-size: 26px; }

/* Summary table */
.summary-wrap {
    background: #151820;
    border: 1px solid #2a2f42;
    border-radius: 12px;
    overflow: hidden;
    margin-top: 2rem;
}
.summary-hdr {
    background: #1c2030;
    padding: 12px 20px;
    font-size: 13px;
    font-weight: 600;
    color: #8b90a8;
    border-bottom: 1px solid #2a2f42;
}

/* Streamlit overrides */
div[data-testid="stNumberInput"] input {
    background: #0d0f14 !important;
    border: 1px solid #363d56 !important;
    border-radius: 7px !important;
    color: #e8eaf0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 13px !important;
    text-align: center !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: #4f8ef7 !important;
    box-shadow: 0 0 0 3px rgba(79,142,247,0.15) !important;
}
div[data-testid="stTextInput"] input {
    background: #1c2030 !important;
    border: 1px solid #363d56 !important;
    border-radius: 7px !important;
    color: #e8eaf0 !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}
div[data-testid="column"] { padding: 0 8px !important; }
label { color: #8b90a8 !important; font-size: 12px !important; }
.stButton > button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 500 !important;
    border-radius: 8px !important;
    border: 1px solid #363d56 !important;
    background: #1c2030 !important;
    color: #e8eaf0 !important;
    transition: all 0.15s !important;
}
.stButton > button:hover {
    background: #2a2f42 !important;
    border-color: #4f8ef7 !important;
    color: #7eb8ff !important;
}
div[data-testid="stExpander"] {
    background: #151820 !important;
    border: 1px solid #2a2f42 !important;
    border-radius: 12px !important;
}
div[data-testid="stExpander"] summary {
    background: #1c2030 !important;
    border-radius: 12px !important;
    color: #e8eaf0 !important;
    font-weight: 600 !important;
}
div[data-testid="metric-container"] {
    background: #1c2030 !important;
    border: 1px solid #2a2f42 !important;
    border-radius: 10px !important;
    padding: 12px !important;
}
[data-testid="stMetricValue"] { color: #7eb8ff !important; font-family: 'DM Mono', monospace !important; }
[data-testid="stMetricLabel"] { color: #8b90a8 !important; font-size: 11px !important; }
hr { border-color: #2a2f42 !important; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ─────────────────────────────────────────────────────────────────
COMPS = [
    {"key": "pret1", "label": "Pre T1", "conducted": 10, "reduced": 6},
    {"key": "t1",    "label": "T1",     "conducted": 20, "reduced": 8},
    {"key": "t2",    "label": "T2",     "conducted": 5,  "reduced": 3},
    {"key": "t3",    "label": "T3",     "conducted": 5,  "reduced": 3},
    {"key": "t4",    "label": "T4",     "conducted": 20, "reduced": 20},
]

def calc_reduced(val, conducted, reduced):
    if val is None or val < 0:
        return 0.0
    val = min(val, conducted)
    return round((val / conducted) * reduced, 2)

def calc_mid(marks):
    total = 0.0
    for c in COMPS:
        v = marks.get(c["key"], 0) or 0
        total += calc_reduced(v, c["conducted"], c["reduced"])
    clas = [marks.get(f"cla{i}", 0) or 0 for i in range(1, 5)]
    t5 = round(sum(clas) / 4, 2)
    total += t5
    return round(total, 2), t5

# ── Session state ────────────────────────────────────────────────────────────
if "subjects" not in st.session_state:
    st.session_state.subjects = [{"id": 1, "name": "Subject 1"}]
    st.session_state.next_id = 2

# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
  <div class="hero-badge">🎓 Engineering Internal Marks</div>
  <div class="hero-title">Internal Marks Calculator</div>
  <div class="hero-sub">Calculate Mid-1 & Mid-2 with auto reduction · Final = (Mid-1 + Mid-2) ÷ 2</div>
  <div class="formula-strip">
    <span class="pill">Pre T1 : <b>10 → 6</b></span>
    <span class="pill">T1 : <b>20 → 8</b></span>
    <span class="pill">T2 : <b>5 → 3</b></span>
    <span class="pill">T3 : <b>5 → 3</b></span>
    <span class="pill">T4 : <b>20 → 20</b></span>
    <span class="pill">T5 : <b>(CLA1+CLA2+CLA3+CLA4) ÷ 4</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ── Add / Clear buttons ──────────────────────────────────────────────────────
col_a, col_b, col_c = st.columns([1, 1, 4])
with col_a:
    if st.button("➕  Add subject"):
        nid = st.session_state.next_id
        st.session_state.subjects.append({"id": nid, "name": f"Subject {nid}"})
        st.session_state.next_id += 1
        st.rerun()
with col_b:
    if st.button("🗑  Clear all"):
        st.session_state.subjects = []
        st.session_state.next_id = 1
        st.rerun()

st.markdown("<br>", unsafe_allow_html=True)

# ── Subject cards ─────────────────────────────────────────────────────────────
summary_rows = []
to_remove = None

for idx, subj in enumerate(st.session_state.subjects):
    sid = subj["id"]

    with st.expander(f"📘  {subj['name']}", expanded=True):

        # Subject name + remove button
        hcol1, hcol2 = st.columns([5, 1])
        with hcol1:
            new_name = st.text_input(
                "Subject name",
                value=subj["name"],
                key=f"name_{sid}",
                label_visibility="collapsed"
            )
            st.session_state.subjects[idx]["name"] = new_name
        with hcol2:
            if st.button("Remove ✕", key=f"del_{sid}"):
                to_remove = sid

        st.markdown("---")

        # Mid-1 and Mid-2 side by side
        m1_col, m2_col = st.columns(2)
        mid_totals = {}

        for mid_key, mid_label, col in [("m1", "🔵  Mid-1", m1_col), ("m2", "🟣  Mid-2", m2_col)]:
            with col:
                st.markdown(f"**{mid_label}**")
                marks = {}

                # Standard components
                for c in COMPS:
                    cc1, cc2, cc3 = st.columns([2, 2, 1.5])
                    with cc1:
                        st.markdown(f"<div style='font-size:12px;color:#8b90a8;font-family:DM Mono,monospace;padding-top:6px;'>{c['label']} <span style='color:#565c78;font-size:10px;'>({c['conducted']}→{c['reduced']})</span></div>", unsafe_allow_html=True)
                    with cc2:
                        v = st.number_input(
                            f"{c['label']} obtained",
                            min_value=0.0,
                            max_value=float(c["conducted"]),
                            value=0.0,
                            step=0.5,
                            key=f"{sid}_{mid_key}_{c['key']}",
                            label_visibility="collapsed"
                        )
                        marks[c["key"]] = v
                    with cc3:
                        r = calc_reduced(v, c["conducted"], c["reduced"])
                        color = "#3ecf6e" if v > 0 else "#565c78"
                        st.markdown(f"<div style='font-family:DM Mono,monospace;font-size:14px;color:{color};padding-top:6px;text-align:center;font-weight:600;'>{r:.2f}</div>", unsafe_allow_html=True)

                # T5 — CLA
                st.markdown("<div style='margin-top:12px;font-size:11px;color:#565c78;text-transform:uppercase;letter-spacing:0.06em;'>T5 — CLA marks (out of 20 each)</div>", unsafe_allow_html=True)
                cla_cols = st.columns(4)
                for i, cc in enumerate(cla_cols, 1):
                    with cc:
                        cv = st.number_input(
                            f"CLA {i}",
                            min_value=0.0,
                            max_value=20.0,
                            value=0.0,
                            step=0.5,
                            key=f"{sid}_{mid_key}_cla{i}"
                        )
                        marks[f"cla{i}"] = cv

                mid_total, t5_avg = calc_mid(marks)
                mid_totals[mid_key] = mid_total

                st.markdown(f"""
                <div style='margin-top:10px;background:#1c2030;border:1px solid #2a2f42;border-radius:8px;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;'>
                  <span style='font-size:12px;color:#8b90a8;'>T5 avg</span>
                  <span style='font-family:DM Mono,monospace;color:#f5a623;font-size:13px;font-weight:600;'>{t5_avg:.2f}</span>
                </div>
                """, unsafe_allow_html=True)

        # Result strip
        m1_val = mid_totals.get("m1", 0)
        m2_val = mid_totals.get("m2", 0)
        final = round((m1_val + m2_val) / 2, 2)

        st.markdown("---")
        rc1, rc2, rc3 = st.columns(3)
        rc1.metric("Mid-1 Total", f"{m1_val:.2f}")
        rc2.metric("Mid-2 Total", f"{m2_val:.2f}")
        rc3.metric("⭐ Final Internal (M1+M2)÷2", f"{final:.2f}")

        status = "✅ Good" if final >= 25 else "⚠️ Low"
        summary_rows.append({
            "Subject": new_name,
            "Mid-1": m1_val,
            "Mid-2": m2_val,
            "Final Internal": final,
            "Status": status
        })

# Remove subject if requested
if to_remove is not None:
    st.session_state.subjects = [s for s in st.session_state.subjects if s["id"] != to_remove]
    st.rerun()

# ── Summary ───────────────────────────────────────────────────────────────────
if summary_rows:
    st.markdown("---")
    st.markdown("### 📊 Summary")

    df = pd.DataFrame(summary_rows)

    def highlight_row(row):
        color = "background-color:#0f2a1a;color:#3ecf6e" if row["Final Internal"] >= 25 else "background-color:#2a1a0f;color:#f5a623"
        return [color if col == "Status" else "" for col in row.index]

    styled = df.style.apply(highlight_row, axis=1).format({
        "Mid-1": "{:.2f}",
        "Mid-2": "{:.2f}",
        "Final Internal": "{:.2f}"
    })

    st.dataframe(styled, use_container_width=True, hide_index=True)

    # Export CSV
    csv_buf = io.StringIO()
    df.to_csv(csv_buf, index=False)
    st.download_button(
        label="⬇️  Download CSV",
        data=csv_buf.getvalue(),
        file_name="internal_marks.csv",
        mime="text/csv"
    )
