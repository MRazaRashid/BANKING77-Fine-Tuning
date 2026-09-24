import html

import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/predict"
HEALTH_URL = "http://127.0.0.1:8000/health"

st.set_page_config(
    page_title="Banking77 AI",
    page_icon="💳",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------
# APPLE-STYLE CSS
# ---------------------------------------------------------

CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --bg: #f5f5f7;
        --card: #ffffff;
        --text: #1d1d1f;
        --muted: #6e6e73;
        --line: #d2d2d7;
        --blue: #0071e3;
        --blue-hover: #0077ed;
        --font: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text",
                "Inter", "Helvetica Neue", Helvetica, Arial, sans-serif;
    }

    /* Hide Streamlit chrome */
    #MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"] {
        display: none !important;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
        font-family: var(--font);
        -webkit-font-smoothing: antialiased;
    }
    .stApp p, .stApp label, textarea, button { font-family: var(--font) !important; }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 760px;
    }

    /* Hero */
    .hero { text-align: center; padding: 40px 0 32px 0; }
    .eyebrow {
        font-size: 17px;
        font-weight: 600;
        color: #bf4800;
        margin-bottom: 14px;
    }
    .hero h1 {
        font-size: clamp(40px, 7.5vw, 72px);
        font-weight: 700;
        line-height: 1.07;
        letter-spacing: -0.03em;
        margin: 0;
        padding: 0;
        color: var(--text);
    }
    .gradient-text {
        background: linear-gradient(90deg, #0071e3 0%, #8e5cf7 50%, #ff6a3d 100%);
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        color: transparent;
    }
    .subtitle {
        color: var(--muted);
        font-size: 21px;
        line-height: 1.4;
        margin: 20px auto 0 auto;
        max-width: 620px;
    }

    .status {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        margin-top: 20px;
        padding: 6px 14px;
        border-radius: 980px;
        background: var(--card);
        border: 1px solid rgba(0, 0, 0, 0.06);
        font-size: 13px;
        color: var(--muted);
    }
    .status-dot { width: 8px; height: 8px; border-radius: 50%; }
    .online .status-dot { background: #30d158; }
    .offline .status-dot { background: #ff453a; }

    /* Section label above the input */
    .input-label {
        font-size: 21px;
        font-weight: 600;
        letter-spacing: -0.01em;
        margin: 8px 0 12px 4px;
    }

    /* Text area: force every layer white, whatever the Streamlit theme is */
    [data-testid="stTextArea"],
    [data-testid="stTextArea"] div,
    [data-testid="stTextArea"] textarea,
    .stTextArea div,
    .stTextArea textarea,
    div[data-baseweb="textarea"],
    div[data-baseweb="base-input"] {
        background: #ffffff !important;
        background-color: #ffffff !important;
    }
    div[data-baseweb="textarea"] {
        border: 1px solid var(--line) !important;
        border-radius: 18px !important;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.04) !important;
        overflow: hidden;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-baseweb="textarea"]:focus-within {
        border-color: var(--blue) !important;
        box-shadow: 0 0 0 4px rgba(0, 113, 227, 0.18) !important;
    }
    [data-testid="stTextArea"] textarea,
    .stTextArea textarea {
        color: #1d1d1f !important;
        -webkit-text-fill-color: #1d1d1f !important;
        caret-color: var(--blue) !important;
        border: none !important;
        box-shadow: none !important;
        outline: none !important;
        font-size: 17px !important;
        padding: 16px !important;
    }
    [data-testid="stTextArea"] textarea::placeholder,
    .stTextArea textarea::placeholder,
    [data-testid="stTextArea"] textarea::-webkit-input-placeholder {
        color: #a1a1a6 !important;
        -webkit-text-fill-color: #a1a1a6 !important;
        opacity: 1 !important;
    }

    /* Primary button: blue pill */
    .stButton > button {
        width: 100%;
        height: 48px;
        border-radius: 980px;
        border: none;
        background: var(--blue);
        color: #ffffff;
        font-size: 17px;
        font-weight: 500;
        transition: background 0.2s ease, transform 0.1s ease;
        box-shadow: none;
    }
    .stButton > button p { color: #ffffff !important; font-size: 17px; font-weight: 500; }
    .stButton > button:hover { background: var(--blue-hover); }
    .stButton > button:active { transform: scale(0.98); }
    .stButton > button:focus:not(:active) { box-shadow: 0 0 0 4px rgba(0, 113, 227, 0.3); }

    /* Example chips: light outlined pills (old and new Streamlit test ids) */
    div[data-testid="column"] .stButton > button,
    div[data-testid="stColumn"] .stButton > button {
        background: var(--card);
        border: 1px solid var(--line);
        height: 40px;
        padding: 0 12px;
        white-space: nowrap;
    }
    div[data-testid="column"] .stButton > button p,
    div[data-testid="stColumn"] .stButton > button p {
        color: var(--text) !important;
        font-size: 13px;
        font-weight: 400;
    }
    div[data-testid="column"] .stButton > button:hover,
    div[data-testid="stColumn"] .stButton > button:hover {
        background: #ececf0;
        border-color: #b8b8bd;
    }

    .try-label { color: var(--muted); font-size: 13px; margin: 16px 0 8px 4px; }

    /* Cards */
    .card {
        background: var(--card);
        border-radius: 28px;
        padding: 28px;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.05);
    }

    .prediction-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 20px;
    }
    .prediction-title { font-size: 24px; font-weight: 700; letter-spacing: -0.02em; }
    .top-badge {
        background: rgba(0, 113, 227, 0.1);
        color: var(--blue);
        padding: 5px 12px;
        border-radius: 980px;
        font-size: 12px;
        font-weight: 600;
    }

    .intent-card {
        background: var(--bg);
        border-radius: 18px;
        padding: 16px 18px;
        margin-bottom: 10px;
    }
    .intent-card.top { padding: 22px 20px; }
    .intent-row { display: flex; justify-content: space-between; align-items: baseline; }
    .intent-name { font-size: 15px; font-weight: 600; color: var(--text); }
    .intent-card.top .intent-name { font-size: 21px; letter-spacing: -0.01em; }
    .confidence { color: var(--muted); font-size: 14px; font-variant-numeric: tabular-nums; }
    .intent-card.top .confidence { color: var(--blue); font-size: 17px; font-weight: 600; }

    .progress-bg {
        margin-top: 12px;
        height: 4px;
        border-radius: 4px;
        background: #e3e3e8;
        overflow: hidden;
    }
    .progress { height: 100%; border-radius: 4px; background: #a1a1a6; }
    .intent-card.top .progress { background: var(--blue); }

    .meta-label { color: var(--muted); font-size: 12px; font-weight: 600; letter-spacing: 0.04em; }
    .meta-value { font-size: 17px; margin-top: 8px; color: var(--text); line-height: 1.4; }

    .footer {
        text-align: center;
        color: #86868b;
        font-size: 12px;
        margin-top: 56px;
        padding-top: 20px;
        border-top: 1px solid var(--line);
    }
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# ---------------------------------------------------------
# HELPERS (HTML strings: no blank lines, no leading indentation)
# ---------------------------------------------------------


@st.cache_data(ttl=10)
def backend_online() -> bool:
    try:
        return requests.get(HEALTH_URL, timeout=2).ok
    except requests.exceptions.RequestException:
        return False


def intent_row(intent: str, confidence: float, top: bool = False) -> str:
    pct = max(0.0, min(confidence * 100, 100.0))
    cls = "intent-card top" if top else "intent-card"
    return (
        f'<div class="{cls}">'
        '<div class="intent-row">'
        f'<div class="intent-name">{html.escape(str(intent))}</div>'
        f'<div class="confidence">{pct:.1f}%</div>'
        "</div>"
        f'<div class="progress-bg"><div class="progress" style="width:{pct:.1f}%"></div></div>'
        "</div>"
    )


def render_results(query: str, predictions: list) -> None:
    rows = "".join(
        intent_row(p["intent"], p["confidence"], top=(i == 0))
        for i, p in enumerate(predictions)
    )

    st.markdown(
        '<div class="card">'
        '<div class="prediction-header">'
        '<div class="prediction-title">Classification</div>'
        '<div class="top-badge">Top match</div>'
        "</div>"
        f"{rows}"
        "</div>",
        unsafe_allow_html=True,
    )

    st.write("")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            '<div class="card">'
            '<div class="meta-label">YOUR QUERY</div>'
            f'<div class="meta-value">{html.escape(query)}</div>'
            "</div>",
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            '<div class="card">'
            '<div class="meta-label">MODEL</div>'
            '<div class="meta-value">Fine-tuned DistilBERT</div>'
            "</div>",
            unsafe_allow_html=True,
        )


def use_example(example: str) -> None:
    st.session_state["query"] = example


# ---------------------------------------------------------
# NAV + HERO
# ---------------------------------------------------------

online = backend_online()
status_class = "online" if online else "offline"
status_text = "Model online" if online else "Backend offline"

st.markdown(
    '<div class="hero">'
    '<div class="eyebrow">Banking77 AI</div>'
    '<h1>Understand every<br><span class="gradient-text">banking question.</span></h1>'
    '<div class="subtitle">Intelligent intent classification, powered by a fine-tuned transformer model.</div>'
    f'<div class="status {status_class}"><span class="status-dot"></span>{status_text}</div>'
    "</div>",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------
# INPUT
# ---------------------------------------------------------

st.markdown('<div class="input-label">What can we help you with?</div>', unsafe_allow_html=True)

text = st.text_area(
    "Banking query",
    key="query",
    placeholder="e.g. Why was my card payment declined?",
    height=130,
    label_visibility="collapsed",
)

st.markdown('<div class="try-label">Try an example</div>', unsafe_allow_html=True)

examples = [
    "Why was my card payment declined?",
    "I forgot my PIN",
    "How can I transfer money?",
]

chip_cols = st.columns([4.0, 2.2, 3.2, 1.0], gap="small")  # last column is an empty spacer
for col, example in zip(chip_cols, examples):
    with col:
        st.button(example, key=f"example_{example}", on_click=use_example, args=(example,))

st.write("")

# ---------------------------------------------------------
# CLASSIFY
# ---------------------------------------------------------

if st.button("Analyse query"):
    query = text.strip()

    if not query:
        st.session_state.pop("result", None)
        st.warning("Please enter a banking question first.")
    else:
        with st.spinner("Analysing your query..."):
            try:
                response = requests.post(API_URL, json={"text": query}, timeout=30)
                response.raise_for_status()
                predictions = response.json()["predictions"]
                st.session_state["result"] = {"query": query, "predictions": predictions}

            except requests.exceptions.ConnectionError:
                st.session_state.pop("result", None)
                st.error("Could not connect to the AI backend. Make sure FastAPI is running on port 8000.")
            except requests.exceptions.Timeout:
                st.session_state.pop("result", None)
                st.error("The AI backend took too long to respond.")
            except requests.exceptions.RequestException as e:
                st.session_state.pop("result", None)
                st.error(f"API request failed: {e}")
            except (KeyError, ValueError, TypeError):
                st.session_state.pop("result", None)
                st.error(
                    "The backend returned an unexpected response. "
                    'Expected JSON like {"predictions": [{"intent": "...", "confidence": 0.93}]}.'
                )

if "result" in st.session_state:
    st.write("")
    render_results(
        st.session_state["result"]["query"],
        st.session_state["result"]["predictions"],
    )

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown(
    '<div class="footer">'
    "Banking77 AI Intent Classifier &nbsp;•&nbsp; "
    "Fine-tuned Transformer Model &nbsp;•&nbsp; FastAPI + Streamlit"
    "</div>",
    unsafe_allow_html=True,
)