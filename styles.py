import streamlit as st
def apply_styles():
    st.markdown("""
    <style>
    :root {
        --bg: #080D19;
        --sidebar: #0C1424;
        --surface: #111C2E;
        --surface-hover: #18263C;
        --border: #26364D;
        --text: #EAF2FC;
        --muted: #94A7BF;
        --accent: #22D3EE;
        --accent-dark: #0891B2;
    }

    /* Main application */
    .stApp {
        background:
            radial-gradient(
                ellipse at 85% 0%,
                rgba(34, 211, 238, 0.07),
                transparent 36%
            ),
            #080D19;
        color: var(--text);
    }

    .block-container {
        max-width: 1440px;
        padding: 2rem 2.5rem 4rem;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #0C1424;
        border-right: 1px solid var(--border);
    }

    [data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        padding: 0.65rem 0.75rem;
        border-radius: 10px;
        transition: background 0.2s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background: #18263C;
    }

    /* Typography */
    h1, h2, h3, h4 {
        color: #F1F7FF !important;
        letter-spacing: -0.035em;
    }

    h1 {
        font-weight: 800 !important;
    }

    p, label {
        line-height: 1.6;
    }

    [data-testid="stCaptionContainer"] {
        color: var(--muted);
    }

    /* Buttons */
    .stButton > button,
    .stFormSubmitButton > button {
        border-radius: 11px;
        border: 1px solid var(--border);
        background: var(--surface);
        color: var(--text);
        min-height: 43px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        border-color: var(--accent);
        background: var(--surface-hover);
        color: var(--accent);
    }

    .stButton > button[kind="primary"],
    .stFormSubmitButton > button[kind="primary"] {
        background: linear-gradient(
            135deg, #22D3EE, #0891B2
        );
        color: #04121C;
        border: none;
        font-weight: 750;
    }

    .stButton > button[kind="primary"]:hover,
    .stFormSubmitButton > button[kind="primary"]:hover {
        background: #67E8F9;
        color: #04121C;
    }

    /* Inputs */
    [data-baseweb="input"],
    [data-baseweb="textarea"],
    [data-baseweb="select"] > div {
        background: #111C2E !important;
        border-color: #293B54 !important;
        border-radius: 11px !important;
    }

    input, textarea {
        color: #EAF2FC !important;
    }

    input::placeholder,
    textarea::placeholder {
        color: #8295AC !important;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: linear-gradient(
            145deg, #142238, #101A2B
        );
        padding: 23px;
        border: 1px solid #293B54;
        border-radius: 17px;
        min-height: 135px;
    }

    [data-testid="stMetricLabel"] {
        color: #A7B7CB;
        font-weight: 500;
    }

    [data-testid="stMetricValue"] {
        color: #EAF7FF;
        font-weight: 800;
        letter-spacing: -0.04em;
    }

    /* Forms */
    [data-testid="stForm"] {
        background: #101A2B;
        border: 1px solid #26364D;
        border-radius: 18px;
        padding: 1.5rem;
    }

    /* Tabs */
    button[data-baseweb="tab"] {
        color: #A7B7CB;
        font-weight: 650;
        padding: 0.8rem 1.1rem;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #22D3EE;
    }

    /* Chat */
    [data-testid="stChatMessage"] {
        background: #111D30;
        border: 1px solid #273B54;
        border-radius: 16px;
        padding: 1rem;
        margin-bottom: 0.7rem;
    }

    [data-testid="stChatInput"] {
        border-radius: 13px;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border: 1px solid #293B54;
        border-radius: 14px;
        overflow: hidden;
    }

    /* Expanders */
    [data-testid="stExpander"] {
        background: #101A2B;
        border: 1px solid #293B54;
        border-radius: 12px;
    }

    /* Dividers */
    hr {
        border-color: #25364D;
        opacity: 0.7;
    }

    /* Custom components */
    .brand-logo {
        font-size: 1.7rem;
        font-weight: 850;
        color: #F4FAFF;
        letter-spacing: -0.055em;
        margin-bottom: 0.1rem;
    }

    .brand-logo span {
        color: #22D3EE;
    }

    .brand-subtitle {
        color: #8298B4;
        font-size: 0.67rem;
        letter-spacing: 0.16em;
        font-weight: 700;
        margin-bottom: 1.4rem;
    }

    .eyebrow {
        color: #22D3EE;
        font-size: 0.7rem;
        letter-spacing: 0.16em;
        font-weight: 750;
        text-transform: uppercase;
        margin-bottom: 0.45rem;
    }

    .page-title {
        color: #F4F8FF;
        font-size: clamp(1.7rem, 3vw, 2.5rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        margin-bottom: 0.3rem;
    }

    .page-description {
        color: #9BADBF;
        font-size: 0.95rem;
        margin-bottom: 1.4rem;
    }

    .hero-panel {
        background: linear-gradient(
            110deg, #142B42, #101A2D 70%
        );
        border: 1px solid #2B4B63;
        border-radius: 20px;
        padding: 1.7rem 2rem;
        margin-bottom: 1.5rem;
    }

    .hero-panel h2 {
        font-size: 1.5rem;
        margin: 0.3rem 0 0.5rem;
    }

    .hero-panel p {
        color: #AEC1D5;
        margin-bottom: 0;
    }

    .section-label {
        color: #EAF2FC;
        font-size: 1.1rem;
        font-weight: 750;
        margin: 1rem 0;
    }

    .feature-card {
        background: #111C2E;
        border: 1px solid #283B52;
        border-radius: 15px;
        padding: 1.2rem;
        min-height: 125px;
        margin-bottom: 0.8rem;
    }

    .feature-card h4 {
        margin: 0 0 0.4rem;
        font-size: 1rem;
    }

    .feature-card p {
        color: #9BADBF;
        font-size: 0.85rem;
        margin: 0;
    }

    .status-pill {
        display: inline-block;
        border-radius: 100px;
        padding: 0.25rem 0.65rem;
        font-size: 0.76rem;
        font-weight: 750;
    }

    .status-open {
        color: #FCD34D;
        background: #45391B;
    }

    .status-progress {
        color: #7DD3FC;
        background: #14364A;
    }

    .status-resolved {
        color: #6EE7B7;
        background: #123E37;
    }

    .sidebar-footer {
        color: #8298B4;
        font-size: 0.76rem;
        line-height: 1.9;
    }

    /* Responsive layout */
    @media (max-width: 768px) {
        .block-container {
            padding: 1rem 1rem 3rem;
        }

        .hero-panel {
            padding: 1.2rem;
        }

        .page-title {
            font-size: 1.65rem;
        }
    }

    
/* MIDNIGHT PRO 2.0 DASHBOARD */

.hero-panel {
    padding: 1.1rem 1.5rem;
    margin-bottom: 1rem;
    border-radius: 16px;
}

.hero-panel h2 {
    font-size: 1.25rem;
    margin: 0.2rem 0;
}

.hero-panel p {
    font-size: 0.85rem;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        145deg, #15253D, #101B2D
    );
    border: 1px solid #2B405B;
    border-radius: 16px;
    padding: 18px 20px;
    min-height: 110px;
}

[data-testid="stMetric"]:hover {
    border-color: #22D3EE;
}

[data-testid="stMetricValue"] {
    color: #F1F8FF;
    font-size: 2rem;
}

[data-testid="stMetricLabel"] {
    color: #9DB1C9;
    font-size: 0.82rem;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px;
}

[data-testid="stSidebar"] [role="radiogroup"]
input[type="radio"] {
    accent-color: #22D3EE;
}

    </style>
    """, unsafe_allow_html=True)
