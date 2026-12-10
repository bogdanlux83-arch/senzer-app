from textwrap import dedent

import streamlit as st


def show_html(content: str) -> None:
    st.html(dedent(content).strip())


st.set_page_config(
    page_title="Senzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

show_html(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
      :root {
        --sz-display: "Syne", sans-serif;
        --sz-sans: "Manrope", system-ui, sans-serif;
        --sz-ink: #0f172a;
        --sz-muted: #475569;
        --sz-line: #cbd5e1;
        --sz-accent: #2563eb;
        --sz-paper: #f8fafc;
      }
      html, body, .stApp, [data-testid="stAppViewContainer"],
      [data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"],
      [data-testid="stCaption"], [data-testid="stAlert"],
      div[data-testid="stButton"] button, .stLinkButton a {
        font-family: var(--sz-sans) !important;
      }
      html, body, .stApp {
        font-size: 17px;
        line-height: 1.55;
        color: var(--sz-ink);
        -webkit-font-smoothing: antialiased;
      }
      .stApp {
        background:
          radial-gradient(900px 480px at 10% -10%, rgba(37, 99, 235, 0.16), transparent 55%),
          radial-gradient(700px 420px at 95% 0%, rgba(14, 165, 233, 0.14), transparent 50%),
          var(--sz-paper);
      }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        max-width: 1100px;
      }
      .sz-hero {
        background: linear-gradient(125deg, #0f172a 0%, #1e3a8a 55%, #2563eb 100%);
        border-radius: 22px;
        padding: 2.4rem 2rem 2.1rem;
        margin-bottom: 1.4rem;
        box-shadow: 0 18px 40px rgba(37, 99, 235, 0.22);
      }
      .sz-tag {
        display: inline-block;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        background: rgba(15, 23, 42, 0.55);
        color: #bfdbfe;
        padding: 0.45rem 0.85rem;
        border-radius: 999px;
        margin-bottom: 0.9rem;
      }
      .sz-brand {
        font-family: var(--sz-display) !important;
        font-size: clamp(2.4rem, 5vw, 3.6rem);
        font-weight: 800;
        margin: 0 0 0.5rem 0;
        line-height: 0.95;
        color: #f8fafc;
        letter-spacing: -0.04em;
      }
      .sz-sub {
        margin: 0;
        font-size: 1.08rem;
        max-width: 36rem;
        line-height: 1.6;
        color: #dbeafe;
      }
      .sz-section {
        font-family: var(--sz-display) !important;
        font-size: 1.7rem;
        font-weight: 700;
        margin: 1.7rem 0 0.8rem;
        color: var(--sz-ink);
        letter-spacing: -0.03em;
      }
      .sz-card {
        background: #fff;
        border: 1px solid var(--sz-line);
        border-radius: 16px;
        padding: 1.2rem 1.25rem;
        margin-bottom: 0.9rem;
        box-shadow: 0 8px 22px rgba(15, 23, 42, 0.05);
      }
      .sz-card h3 {
        font-family: var(--sz-display) !important;
        margin: 0 0 0.4rem 0;
        font-size: 1.25rem;
        color: var(--sz-ink);
      }
      .sz-card p {
        margin: 0;
        color: var(--sz-muted);
        font-size: 1rem;
        line-height: 1.55;
      }
      .sz-footer {
        text-align: center;
        color: var(--sz-muted);
        font-size: 0.95rem;
        margin-top: 2.4rem;
        padding-top: 1.2rem;
        border-top: 1px solid var(--sz-line);
      }
      div[data-testid="stButton"] button {
        border-radius: 12px !important;
        font-weight: 700 !important;
        background: #eff6ff !important;
        color: #1e40af !important;
        border: 2px solid #2563eb !important;
      }
    </style>
    """
)

show_html(
    """
    <div class="sz-hero">
      <div class="sz-tag">Coming soon</div>
      <p class="sz-brand">Senzer</p>
      <p class="sz-sub">
        A new Streamlit app shell — ready for features, pages, and content as you add them.
      </p>
    </div>
    """
)

show_html('<p class="sz-section">Overview</p>')
show_html(
    """
    <div class="sz-card">
      <h3>Starter build</h3>
      <p>
        This is the base Senzer app. Drop in pages, auth, data, and design next —
        the project is set up like your other Streamlit apps.
      </p>
    </div>
    """
)

show_html('<p class="sz-section">Next</p>')
col1, col2 = st.columns(2, gap="large")
with col1:
    show_html(
        """
        <div class="sz-card">
          <h3>Add features</h3>
          <p>Login, tools, dashboards, or whatever Senzer becomes.</p>
        </div>
        """
    )
with col2:
    show_html(
        """
        <div class="sz-card">
          <h3>Ship it</h3>
          <p>Push this folder to GitHub, then deploy on Streamlit Cloud.</p>
        </div>
        """
    )

show_html(
    """
    <div class="sz-footer">
      Senzer · starter app
    </div>
    """
)
