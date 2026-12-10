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
        --sz-ink: #e2e8f0;
        --sz-muted: #94a3b8;
        --sz-line: #1e293b;
        --sz-accent: #1e3a8a;
        --sz-paper: #000000;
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
      .stApp,
      [data-testid="stAppViewContainer"],
      [data-testid="stHeader"],
      section.main {
        background: #000000 !important;
      }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        max-width: 1100px;
      }
      .sz-hero {
        background: transparent;
        border-radius: 0;
        padding: 1.2rem 0 0.8rem;
        margin-bottom: 1rem;
        box-shadow: none;
      }
      .sz-tag {
        display: none;
      }
      .sz-brand {
        font-family: var(--sz-display) !important;
        font-size: clamp(2.8rem, 6vw, 4.2rem);
        font-weight: 800;
        margin: 0 0 0.5rem 0;
        line-height: 0.95;
        color: #1e3a8a;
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
      <div class="sz-tag">Senzer</div>
      <p class="sz-brand">Senzer</p>
      <p class="sz-sub"></p>
    </div>
    """
)
