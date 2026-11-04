st.markdown("""
<style>
/* App background and content width */
.stApp {
    background:
        radial-gradient(ellipse at top left, rgba(99,102,241,.18), transparent 35%),
        linear-gradient(135deg, #080f1f 0%, #111b33 55%, #0b1220 100%);
    color: #eef2ff;
}
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a31 0%, #0b1220 100%);
    border-right: 1px solid rgba(148,163,184,.16);
}
[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

/* Typography */
h1, h2, h3 {
    color: #f8fafc !important;
    letter-spacing: -0.035em;
}
h1 { font-size: clamp(2rem, 4vw, 3rem) !important; }
h2 { font-size: 1.65rem !important; }
h3 { font-size: 1.2rem !important; }
p, label, .stCaption {
    color: #cbd5e1;
}

/* Top header */
.kl-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    padding: 1.2rem 1.4rem;
    margin-bottom: 1.5rem;
    border: 1px solid rgba(148,163,184,.18);
    border-radius: 22px;
    background: linear-gradient(110deg, rgba(30,41,74,.96), rgba(17,24,39,.92));
    box-shadow: 0 18px 50px rgba(0,0,0,.18);
}
.kl-title {
    font-size: clamp(1.5rem, 3vw, 2.2rem);
    font-weight: 850;
    letter-spacing: -0.04em;
    color: #fff;
}
.kl-subtitle {
    margin-top: .35rem;
    font-size: .9rem;
    color: #a5b4fc;
}
.kl-logo {
    width: 78px;
    height: 68px;
    object-fit: contain;
    background: white;
    border-radius: 16px;
    padding: 7px;
    box-shadow: 0 8px 24px rgba(0,0,0,.18);
}

/* Metric cards */
[data-testid="stMetric"] {
    padding: 1.15rem 1.25rem;
    border-radius: 18px;
    background: linear-gradient(145deg, rgba(30,41,74,.95), rgba(20,29,50,.95));
    border: 1px solid rgba(148,163,184,.18);
    box-shadow: 0 12px 28px rgba(0,0,0,.15);
}
[data-testid="stMetricLabel"] {
    color: #a5b4fc !important;
    font-size: .88rem;
}
[data-testid="stMetricValue"] {
    color: #fff !important;
    font-weight: 800;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: .45rem;
    border-bottom: 1px solid rgba(148,163,184,.18);
}
.stTabs [data-baseweb="tab"] {
    height: 3rem;
    padding: 0 1.1rem;
    border-radius: 12px 12px 0 0;
    color: #cbd5e1;
    background: rgba(30,41,59,.45);
}
.stTabs [aria-selected="true"] {
    color: #fff !important;
    background: linear-gradient(120deg, #6366f1, #4f46e5) !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    min-height: 2.8rem;
    border: 1px solid rgba(165,180,252,.25);
    border-radius: 12px;
    color: white;
    font-weight: 700;
    background: linear-gradient(115deg, #6366f1, #4f46e5);
    box-shadow: 0 8px 20px rgba(79,70,229,.2);
    transition: transform .15s ease, box-shadow .15s ease;
}
.stButton > button:hover,
.stFormSubmitButton > button:hover {
    color: white;
    border-color: #a5b4fc;
    transform: translateY(-1px);
    box-shadow: 0 12px 26px rgba(79,70,229,.32);
}

/* Inputs */
[data-baseweb="input"] > div,
[data-baseweb="textarea"] > div,
[data-baseweb="select"] > div {
    background: #111c32;
    border: 1px solid #334155;
    border-radius: 11px;
}
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    color: #f8fafc;
}
[data-baseweb="input"]:focus-within > div,
[data-baseweb="textarea"]:focus-within > div {
    border-color: #818cf8;
    box-shadow: 0 0 0 2px rgba(129,140,248,.15);
}

/* Forms, tables, charts */
[data-testid="stForm"],
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid rgba(148,163,184,.18);
    border-radius: 16px;
    overflow: hidden;
}
[data-testid="stForm"] {
    padding: 1.25rem;
    background: rgba(17,28,50,.72);
}
[data-testid="stDataFrame"] {
    background: rgba(17,28,50,.7);
}
hr {
    border-color: rgba(148,163,184,.18);
}
[data-testid="stAlert"] {
    border-radius: 14px;
}

/* Small screens */
@media (max-width: 700px) {
    .block-container {
        padding: 1rem .8rem 2rem .8rem;
    }
    .kl-header {
        padding: 1rem;
        border-radius: 16px;
    }
    .kl-logo {
        width: 58px;
        height: 54px;
    }
}
</style>
""", unsafe_allow_html=True)