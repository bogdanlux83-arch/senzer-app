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
        background:
          radial-gradient(ellipse 42% 70% at 0% 40%, rgba(255, 80, 80, 0.12), transparent 60%),
          radial-gradient(ellipse 42% 70% at 100% 55%, rgba(80, 180, 255, 0.12), transparent 60%),
          radial-gradient(ellipse 50% 40% at 50% 0%, rgba(255, 220, 100, 0.08), transparent 55%),
          #050508 !important;
      }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        position: relative;
        z-index: 1;
        padding-top: 1.2rem;
        padding-bottom: 2.5rem;
        max-width: 1100px;
      }
      .sz-lights {
        position: fixed;
        top: 0;
        bottom: 0;
        width: 54px;
        z-index: 0;
        pointer-events: none;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-evenly;
        padding: 1.2rem 0;
      }
      .sz-lights.left { left: 8px; }
      .sz-lights.right { right: 8px; }
      .sz-lights::before {
        content: "";
        position: absolute;
        top: 0;
        bottom: 0;
        left: 50%;
        width: 2px;
        transform: translateX(-50%);
        background: linear-gradient(
          180deg,
          transparent,
          rgba(255,255,255,0.18) 8%,
          rgba(255,255,255,0.18) 92%,
          transparent
        );
        opacity: 0.55;
      }
      .sz-bulb {
        position: relative;
        width: 14px;
        height: 20px;
        border-radius: 45% 45% 55% 55%;
        flex-shrink: 0;
        box-shadow:
          0 0 10px currentColor,
          0 0 22px currentColor,
          0 0 36px color-mix(in srgb, currentColor 55%, transparent);
        animation: szTwinkle 1.8s ease-in-out infinite;
      }
      .sz-bulb::before {
        content: "";
        position: absolute;
        top: -5px;
        left: 50%;
        width: 8px;
        height: 6px;
        transform: translateX(-50%);
        border-radius: 2px;
        background: #9ca3af;
        box-shadow: 0 0 0 1px rgba(0,0,0,0.35);
      }
      .sz-bulb.c1 { color: #ff4d4d; background: radial-gradient(circle at 35% 30%, #ffb3b3, #ff4d4d 55%, #b91c1c); animation-delay: 0s; }
      .sz-bulb.c2 { color: #4ade80; background: radial-gradient(circle at 35% 30%, #bbf7d0, #4ade80 55%, #15803d); animation-delay: 0.25s; }
      .sz-bulb.c3 { color: #60a5fa; background: radial-gradient(circle at 35% 30%, #bfdbfe, #60a5fa 55%, #1d4ed8); animation-delay: 0.5s; }
      .sz-bulb.c4 { color: #fbbf24; background: radial-gradient(circle at 35% 30%, #fde68a, #fbbf24 55%, #b45309); animation-delay: 0.75s; }
      .sz-bulb.c5 { color: #c084fc; background: radial-gradient(circle at 35% 30%, #e9d5ff, #c084fc 55%, #7e22ce); animation-delay: 1s; }
      .sz-bulb.c6 { color: #fb7185; background: radial-gradient(circle at 35% 30%, #fecdd3, #fb7185 55%, #be123c); animation-delay: 1.25s; }
      @keyframes szTwinkle {
        0%, 100% { opacity: 0.55; filter: brightness(0.85); transform: scale(0.96); }
        50% { opacity: 1; filter: brightness(1.25); transform: scale(1.05); }
      }
      @media (max-width: 700px) {
        .sz-lights { width: 34px; }
        .sz-lights.left { left: 2px; }
        .sz-lights.right { right: 2px; }
        .sz-bulb { width: 10px; height: 15px; }
      }
    </style>
    <div class="sz-lights left" aria-hidden="true">
      <span class="sz-bulb c1"></span><span class="sz-bulb c2"></span><span class="sz-bulb c3"></span>
      <span class="sz-bulb c4"></span><span class="sz-bulb c5"></span><span class="sz-bulb c6"></span>
      <span class="sz-bulb c1"></span><span class="sz-bulb c3"></span><span class="sz-bulb c2"></span>
      <span class="sz-bulb c5"></span><span class="sz-bulb c4"></span><span class="sz-bulb c6"></span>
    </div>
    <div class="sz-lights right" aria-hidden="true">
      <span class="sz-bulb c3"></span><span class="sz-bulb c5"></span><span class="sz-bulb c1"></span>
      <span class="sz-bulb c6"></span><span class="sz-bulb c2"></span><span class="sz-bulb c4"></span>
      <span class="sz-bulb c5"></span><span class="sz-bulb c1"></span><span class="sz-bulb c3"></span>
      <span class="sz-bulb c4"></span><span class="sz-bulb c6"></span><span class="sz-bulb c2"></span>
    </div>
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
