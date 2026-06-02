"""
Bank Management System — Streamlit UI
Run with: streamlit run bank_app.py
"""

import json
import random
import string
from pathlib import Path

import streamlit as st

# ─────────────────────────────────────────
#  Page Config  (MUST be first Streamlit call)
# ─────────────────────────────────────────
st.set_page_config(
    page_title="NovBank",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────
#  Global CSS
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── Root palette ── */
:root {
    --bg:       #0a0e1a;
    --surface:  #111827;
    --card:     #161d2e;
    --border:   #1e2d45;
    --accent:   #3b82f6;
    --accent2:  #06b6d4;
    --green:    #10b981;
    --red:      #ef4444;
    --yellow:   #f59e0b;
    --text:     #e2e8f0;
    --muted:    #64748b;
}

/* ── Global resets ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: var(--surface) !important; }
section.main > div { padding-top: 1.5rem !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer { visibility: hidden; }

/* ── Hero banner ── */
.hero {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero-logo {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 60%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
    margin-bottom: 0.25rem;
}
.hero-sub {
    color: var(--muted);
    font-size: 0.9rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}

/* ── Stat cards ── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.75rem;
    margin-bottom: 1.5rem;
}
.stat-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.stat-label {
    font-size: 0.7rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.4rem;
}
.stat-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--text);
}
.stat-value.green { color: var(--green); }
.stat-value.blue  { color: var(--accent); }

/* ── Account card ── */
.account-card {
    background: linear-gradient(135deg, #1e3a5f 0%, #1a2744 100%);
    border: 1px solid #2a4a7f;
    border-radius: 16px;
    padding: 1.6rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}
.account-card::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 120px; height: 120px;
    background: radial-gradient(circle, rgba(59,130,246,0.15), transparent 70%);
    border-radius: 50%;
}
.account-name {
    font-family: 'Syne', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    margin-bottom: 0.2rem;
}
.account-no {
    font-size: 0.78rem;
    color: var(--muted);
    letter-spacing: 0.12em;
    font-family: monospace;
}
.account-balance {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: var(--green);
    margin-top: 0.8rem;
}
.account-balance-label {
    font-size: 0.72rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
}
.account-meta {
    display: flex;
    gap: 1.5rem;
    margin-top: 1rem;
    font-size: 0.8rem;
    color: var(--muted);
}

/* ── Section heading ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Info box ── */
.info-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 8px;
    padding: 0.9rem 1rem;
    font-size: 0.85rem;
    color: var(--muted);
    margin-bottom: 1rem;
}

/* ── Success / error banners ── */
.banner-success {
    background: rgba(16,185,129,0.1);
    border: 1px solid rgba(16,185,129,0.3);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #6ee7b7;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
}
.banner-error {
    background: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.3);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #fca5a5;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
}
.banner-warn {
    background: rgba(245,158,11,0.1);
    border: 1px solid rgba(245,158,11,0.3);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    color: #fcd34d;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
}

/* ── Streamlit widget overrides ── */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(59,130,246,0.2) !important;
}
label { color: var(--muted) !important; font-size: 0.82rem !important; }

/* Primary button */
.stButton > button[kind="primary"],
.stButton > button {
    background: linear-gradient(135deg, var(--accent), var(--accent2)) !important;
    border: none !important;
    border-radius: 8px !important;
    color: white !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    padding: 0.55rem 1.4rem !important;
    width: 100%;
    transition: opacity 0.2s;
}
.stButton > button:hover { opacity: 0.88 !important; }

/* Tabs */
button[data-baseweb="tab"] {
    background: transparent !important;
    border-radius: 8px 8px 0 0 !important;
    font-family: 'DM Sans', sans-serif !important;
    color: var(--muted) !important;
    font-size: 0.85rem !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--text) !important;
    background: var(--card) !important;
}
[data-testid="stTabs"] [role="tablist"] {
    background: var(--surface) !important;
    border-radius: 10px 10px 0 0 !important;
    gap: 0.25rem !important;
    padding: 0.3rem 0.3rem 0 !important;
}
[data-testid="stTabContent"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
    border-radius: 0 0 12px 12px !important;
    padding: 1.4rem 1.2rem !important;
}

/* Divider */
hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }

/* Selectbox */
div[data-testid="stSelectbox"] > div > div {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
#  Backend helpers
# ─────────────────────────────────────────
DATABASE_FILE = "database.json"
MIN_AGE = 12
PIN_LENGTH = 4


def load_data() -> list[dict]: # type: ignore
    path = Path(DATABASE_FILE)
    if path.exists():
        try:
            with open(path) as f:
                return json.load(f)
        except json.JSONDecodeError:
            return [] # type: ignore
    return [] # type: ignore


def save_data(data: list[dict]) -> None: # type: ignore
    with open(DATABASE_FILE, "w") as f:
        json.dump(data, f, indent=2)


def generate_account_number() -> str:
    chars = random.choices(string.ascii_uppercase, k=8) + random.choices(string.digits, k=4)
    random.shuffle(chars)
    return "".join(chars)


def find_user(data: list[dict], account_no: str, pin: str) -> dict | None: # type: ignore
    if not pin.isdigit():
        return None
    for account in data: # type: ignore
        if account["account_no"] == account_no.strip().upper() and account["pin"] == int(pin):
            return account # type: ignore
    return None


# ─────────────────────────────────────────
#  Session state bootstrap
# ─────────────────────────────────────────
if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data  # type: ignore # convenient alias


# ─────────────────────────────────────────
#  Hero
# ─────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-logo">🏦 NovBank</div>
    <div class="hero-sub">Personal Banking · Secure · Simple</div>
</div>
""", unsafe_allow_html=True)

# ── Stats bar ──
total_accounts = len(data) # type: ignore
total_balance  = sum(a["balance"] for a in data) # type: ignore
avg_balance    = (total_balance / total_accounts) if total_accounts else 0

st.markdown(f"""
<div class="stat-grid">
    <div class="stat-card">
        <div class="stat-label">Total Accounts</div>
        <div class="stat-value blue">{total_accounts}</div>
    </div>
    <div class="stat-card">
        <div class="stat-label">Total Deposits</div>
        <div class="stat-value green">${total_balance:,.2f}</div>
    </div>
    <div class="stat-card">
        <div class="stat-label">Average Balance</div>
        <div class="stat-value">${avg_balance:,.2f}</div>
    </div>
</div>
""", unsafe_allow_html=True)