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
        top: -12px;
        width: min(170px, 28vw);
        height: min(92vh, 920px);
        z-index: 0;
        pointer-events: none;
        overflow: visible;
      }
      .sz-lights.left {
        left: 0;
        animation: szSwayL 5.5s ease-in-out infinite;
        transform-origin: 40% 0%;
      }
      .sz-lights.right {
        right: 0;
        animation: szSwayR 6.2s ease-in-out infinite;
        transform-origin: 60% 0%;
      }
      .sz-lights svg {
        width: 100%;
        height: 100%;
        overflow: visible;
        display: block;
      }
      .sz-wire {
        fill: none;
        stroke: rgba(210, 210, 220, 0.55);
        stroke-width: 2.2;
        stroke-linecap: round;
      }
      .sz-bulb {
        transform-box: fill-box;
        transform-origin: center top;
        animation: szTwinkle 1.9s ease-in-out infinite;
      }
      .sz-bulb:nth-child(3n) { animation-delay: 0.35s; }
      .sz-bulb:nth-child(3n+1) { animation-delay: 0.7s; }
      .sz-bulb:nth-child(3n+2) { animation-delay: 1.1s; }
      @keyframes szTwinkle {
        0%, 100% { opacity: 0.55; filter: brightness(0.8); }
        50% { opacity: 1; filter: brightness(1.35); }
      }
      @keyframes szSwayL {
        0%, 100% { transform: rotate(-2.2deg) translateX(0); }
        50% { transform: rotate(2.8deg) translateX(6px); }
      }
      @keyframes szSwayR {
        0%, 100% { transform: rotate(2.2deg) translateX(0); }
        50% { transform: rotate(-2.8deg) translateX(-6px); }
      }
      @media (max-width: 700px) {
        .sz-lights { width: min(92px, 22vw); height: 78vh; }
      }
    </style>
    <div class="sz-lights left" aria-hidden="true">
      <svg viewBox="0 0 160 900" preserveAspectRatio="xMidYMin meet">
        <path class="sz-wire" d="M78 0
          C 118 70, 28 120, 72 180
          C 120 245, 22 300, 80 360
          C 135 420, 30 475, 76 540
          C 125 605, 35 660, 82 725
          C 128 780, 48 830, 74 890" />
        <g class="sz-bulb" transform="translate(92 78)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#ff4d4d" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#ff4d4d" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(48 150)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#4ade80" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#4ade80" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(95 230)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#60a5fa" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#60a5fa" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(42 310)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fbbf24" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fbbf24" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(98 390)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#c084fc" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#c084fc" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(46 470)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fb7185" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fb7185" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(100 550)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#ff4d4d" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#ff4d4d" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(50 630)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#4ade80" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#4ade80" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(96 710)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#60a5fa" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#60a5fa" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(58 790)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fbbf24" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fbbf24" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(84 860)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#c084fc" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#c084fc" opacity="0.22" /></g>
      </svg>
    </div>
    <div class="sz-lights right" aria-hidden="true">
      <svg viewBox="0 0 160 900" preserveAspectRatio="xMidYMin meet">
        <path class="sz-wire" d="M82 0
          C 42 70, 132 120, 88 180
          C 40 245, 138 300, 80 360
          C 25 420, 130 475, 84 540
          C 35 605, 125 660, 78 725
          C 32 780, 112 830, 86 890" />
        <g class="sz-bulb" transform="translate(68 78)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#60a5fa" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#60a5fa" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(112 150)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#c084fc" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#c084fc" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(65 230)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#ff4d4d" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#ff4d4d" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(118 310)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fb7185" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fb7185" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(62 390)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#4ade80" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#4ade80" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(114 470)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fbbf24" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fbbf24" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(60 550)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#c084fc" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#c084fc" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(110 630)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#ff4d4d" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#ff4d4d" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(64 710)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#60a5fa" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#60a5fa" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(102 790)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#fbbf24" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#fbbf24" opacity="0.22" /></g>
        <g class="sz-bulb" transform="translate(76 860)"><ellipse cx="0" cy="12" rx="8" ry="11" fill="#4ade80" /><rect x="-4" y="-2" width="8" height="5" rx="1" fill="#9ca3af" /><circle cx="0" cy="10" r="14" fill="#4ade80" opacity="0.22" /></g>
      </svg>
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
