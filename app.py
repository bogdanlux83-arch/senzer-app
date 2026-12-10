from textwrap import dedent

import streamlit as st
import streamlit.components.v1 as components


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
        --sz-purple: #a855f7;
        --sz-purple-deep: #7e22ce;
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
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
        max-width: 1100px;
      }
    </style>
    """
)

components.html(
    """
    <link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&display=swap" rel="stylesheet">
    <style>
      html, body {
        margin: 0;
        background: transparent;
        overflow: hidden;
      }
      .wrap {
        display: flex;
        align-items: center;
        justify-content: flex-start;
        min-height: 180px;
        padding: 0.4rem 0.2rem 0.8rem;
      }
      .bubble {
        --rx: 0deg;
        --ry: 0deg;
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 1.15rem 2.4rem;
        border-radius: 999px;
        border: 3px solid #a855f7;
        background:
          radial-gradient(circle at 30% 25%, rgba(168, 85, 247, 0.28), transparent 55%),
          rgba(10, 6, 18, 0.92);
        box-shadow:
          0 0 0 1px rgba(168, 85, 247, 0.25),
          0 0 28px rgba(168, 85, 247, 0.35),
          inset 0 1px 0 rgba(255, 255, 255, 0.08);
        cursor: pointer;
        user-select: none;
        transform: perspective(700px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1);
        transition:
          transform 0.18s ease,
          box-shadow 0.25s ease,
          border-color 0.25s ease,
          background 0.25s ease;
        will-change: transform;
      }
      .bubble:hover {
        border-color: #c084fc;
        box-shadow:
          0 0 0 1px rgba(192, 132, 252, 0.45),
          0 0 42px rgba(168, 85, 247, 0.55),
          inset 0 1px 0 rgba(255, 255, 255, 0.12);
        transform: perspective(700px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1.05);
      }
      .bubble:active {
        transform: perspective(700px) rotateX(var(--rx)) rotateY(var(--ry)) scale(0.97);
      }
      .bubble.pop {
        animation: pop 0.55s cubic-bezier(0.22, 1, 0.36, 1);
      }
      @keyframes pop {
        0% { transform: perspective(700px) scale(1); }
        35% { transform: perspective(700px) scale(1.12); }
        100% { transform: perspective(700px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1.05); }
      }
      .title {
        margin: 0;
        font-family: Syne, sans-serif;
        font-size: clamp(2.6rem, 6vw, 4rem);
        font-weight: 800;
        letter-spacing: -0.04em;
        line-height: 1;
        color: #1e3a8a;
        text-shadow: 0 0 18px rgba(30, 58, 138, 0.35);
      }
      .hint {
        position: absolute;
        left: 50%;
        bottom: -1.6rem;
        transform: translateX(-50%);
        font-family: system-ui, sans-serif;
        font-size: 0.72rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: rgba(168, 85, 247, 0.7);
        white-space: nowrap;
        pointer-events: none;
        opacity: 0.85;
      }
    </style>
    <div class="wrap">
      <button class="bubble" id="bubble" type="button" aria-label="Senzer">
        <p class="title">Senzer</p>
        <span class="hint">Hover · click</span>
      </button>
    </div>
    <script>
      const bubble = document.getElementById("bubble");
      bubble.addEventListener("pointermove", (e) => {
        const r = bubble.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width;
        const y = (e.clientY - r.top) / r.height;
        const ry = (x - 0.5) * 18;
        const rx = (0.5 - y) * 14;
        bubble.style.setProperty("--rx", rx.toFixed(2) + "deg");
        bubble.style.setProperty("--ry", ry.toFixed(2) + "deg");
      });
      bubble.addEventListener("pointerleave", () => {
        bubble.style.setProperty("--rx", "0deg");
        bubble.style.setProperty("--ry", "0deg");
      });
      bubble.addEventListener("click", () => {
        bubble.classList.remove("pop");
        void bubble.offsetWidth;
        bubble.classList.add("pop");
      });
    </script>
    """,
    height=220,
    scrolling=False,
)
