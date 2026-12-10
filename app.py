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
        background: #050508 !important;
      }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        position: relative;
        z-index: 1;
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
        max-width: 1100px;
      }
      .sz-party {
        position: fixed;
        top: 0;
        bottom: 0;
        width: min(180px, 22vw);
        z-index: 0;
        pointer-events: none;
      }
      .sz-party.left {
        left: 0;
        background:
          radial-gradient(ellipse 90% 28% at 0% 18%, rgba(168, 85, 247, 0.22), transparent 70%),
          radial-gradient(ellipse 80% 24% at 8% 48%, rgba(192, 132, 252, 0.14), transparent 72%),
          radial-gradient(ellipse 85% 26% at 0% 78%, rgba(126, 34, 206, 0.16), transparent 70%);
        animation: szPartySoft 7s ease-in-out infinite;
      }
      .sz-party.right {
        right: 0;
        background:
          radial-gradient(ellipse 90% 28% at 100% 22%, rgba(168, 85, 247, 0.2), transparent 70%),
          radial-gradient(ellipse 80% 24% at 92% 52%, rgba(192, 132, 252, 0.13), transparent 72%),
          radial-gradient(ellipse 85% 26% at 100% 82%, rgba(126, 34, 206, 0.15), transparent 70%);
        animation: szPartySoft 8.2s ease-in-out infinite reverse;
      }
      .sz-party::after {
        content: "";
        position: absolute;
        inset: 8% 18%;
        border-radius: 999px;
        background: linear-gradient(
          180deg,
          transparent,
          rgba(168, 85, 247, 0.08) 20%,
          rgba(192, 132, 252, 0.1) 50%,
          rgba(168, 85, 247, 0.08) 80%,
          transparent
        );
        filter: blur(18px);
      }
      @keyframes szPartySoft {
        0%, 100% { opacity: 0.55; filter: brightness(0.95); }
        50% { opacity: 0.85; filter: brightness(1.08); }
      }
      @media (max-width: 700px) {
        .sz-party { width: min(88px, 18vw); }
      }
    </style>
    <div class="sz-party left" aria-hidden="true"></div>
    <div class="sz-party right" aria-hidden="true"></div>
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
        justify-content: center;
        width: 100%;
        min-height: 70vh;
        padding: clamp(2.5rem, 6vh, 4rem) clamp(1.5rem, 4vw, 3rem);
        box-sizing: border-box;
      }
      .bubble {
        --rx: 0deg;
        --ry: 0deg;
        --s: 1;
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: min(78vw, 760px);
        min-height: clamp(8rem, 24vh, 13.5rem);
        padding: clamp(1.4rem, 3.5vw, 2.6rem) clamp(1.8rem, 5vw, 4rem);
        border-radius: 999px;
        border: 4px solid #a855f7;
        background:
          radial-gradient(circle at 30% 25%, rgba(168, 85, 247, 0.28), transparent 55%),
          rgba(10, 6, 18, 0.92);
        box-shadow:
          0 0 0 1px rgba(168, 85, 247, 0.25),
          0 0 40px rgba(168, 85, 247, 0.4),
          inset 0 1px 0 rgba(255, 255, 255, 0.08);
        cursor: pointer;
        user-select: none;
        transform-origin: center center;
        transform: perspective(900px) rotateX(var(--rx)) rotateY(var(--ry)) scale(var(--s));
        transition:
          transform 0.18s ease,
          box-shadow 0.25s ease,
          border-color 0.25s ease,
          background 0.25s ease;
        will-change: transform;
      }
      .bubble:hover {
        --s: 1.03;
        border-color: #c084fc;
        box-shadow:
          0 0 0 1px rgba(192, 132, 252, 0.45),
          0 0 48px rgba(168, 85, 247, 0.55),
          inset 0 1px 0 rgba(255, 255, 255, 0.12);
      }
      .bubble:active {
        --s: 0.98;
      }
      .bubble.pop {
        animation: pop 0.55s cubic-bezier(0.22, 1, 0.36, 1);
      }
      @keyframes pop {
        0% { transform: perspective(900px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1); }
        35% { transform: perspective(900px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1.05); }
        100% { transform: perspective(900px) rotateX(var(--rx)) rotateY(var(--ry)) scale(1.03); }
      }
      .title {
        margin: 0;
        font-family: Syne, sans-serif;
        font-size: clamp(3.4rem, 11vw, 7.2rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        line-height: 1;
        color: #1e3a8a;
        text-shadow: 0 0 22px rgba(30, 58, 138, 0.4);
      }
    </style>
    <div class="wrap">
      <button class="bubble" id="bubble" type="button" aria-label="Senzer">
        <p class="title">Senzer</p>
      </button>
    </div>
    <script>
      const bubble = document.getElementById("bubble");
      bubble.addEventListener("pointermove", (e) => {
        const r = bubble.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width;
        const y = (e.clientY - r.top) / r.height;
        const ry = (x - 0.5) * 10;
        const rx = (0.5 - y) * 8;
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
    height=560,
    scrolling=False,
)
