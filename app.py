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
      .sz-strip {
        position: fixed;
        z-index: 0;
        pointer-events: none;
      }
      .sz-strip.top {
        top: 0;
        left: 0;
        right: 0;
        height: 10px;
        background:
          linear-gradient(
            90deg,
            rgba(168, 85, 247, 0.15),
            rgba(192, 132, 252, 0.85) 12%,
            rgba(168, 85, 247, 0.55) 28%,
            rgba(216, 180, 254, 0.9) 45%,
            rgba(168, 85, 247, 0.5) 62%,
            rgba(192, 132, 252, 0.85) 78%,
            rgba(168, 85, 247, 0.15)
          );
        box-shadow:
          0 0 14px rgba(168, 85, 247, 0.55),
          0 0 34px rgba(168, 85, 247, 0.35),
          0 18px 50px rgba(126, 34, 206, 0.22);
        animation: szStripPulse 5.5s ease-in-out infinite;
      }
      .sz-strip.top::after {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        top: 0;
        height: 70px;
        background: linear-gradient(180deg, rgba(168, 85, 247, 0.28), transparent 85%);
        filter: blur(16px);
        opacity: 0.85;
      }
      .sz-strip.side {
        top: 0;
        bottom: 0;
        width: 8px;
        background:
          linear-gradient(
            180deg,
            rgba(168, 85, 247, 0.2),
            rgba(192, 132, 252, 0.8) 14%,
            rgba(168, 85, 247, 0.45) 32%,
            rgba(216, 180, 254, 0.85) 50%,
            rgba(168, 85, 247, 0.45) 68%,
            rgba(192, 132, 252, 0.8) 86%,
            rgba(168, 85, 247, 0.2)
          );
        animation: szStripPulse 6.8s ease-in-out infinite;
      }
      .sz-strip.left {
        left: 0;
        box-shadow:
          0 0 14px rgba(168, 85, 247, 0.5),
          0 0 30px rgba(168, 85, 247, 0.3),
          18px 0 48px rgba(126, 34, 206, 0.2);
      }
      .sz-strip.right {
        right: 0;
        box-shadow:
          0 0 14px rgba(168, 85, 247, 0.5),
          0 0 30px rgba(168, 85, 247, 0.3),
          -18px 0 48px rgba(126, 34, 206, 0.2);
        animation-delay: -2.2s;
      }
      .sz-strip.left::after,
      .sz-strip.right::after {
        content: "";
        position: absolute;
        top: 0;
        bottom: 0;
        width: 64px;
        filter: blur(18px);
        opacity: 0.8;
      }
      .sz-strip.left::after {
        left: 0;
        background: linear-gradient(90deg, rgba(168, 85, 247, 0.32), transparent 90%);
      }
      .sz-strip.right::after {
        right: 0;
        background: linear-gradient(270deg, rgba(168, 85, 247, 0.32), transparent 90%);
      }
      @keyframes szStripPulse {
        0%, 100% { opacity: 0.55; filter: brightness(0.92); }
        50% { opacity: 1; filter: brightness(1.12); }
      }
      @media (max-width: 700px) {
        .sz-strip.top { height: 7px; }
        .sz-strip.side { width: 5px; }
        .sz-strip.left::after,
        .sz-strip.right::after { width: 40px; }
      }
    </style>
    <div class="sz-strip top" aria-hidden="true"></div>
    <div class="sz-strip side left" aria-hidden="true"></div>
    <div class="sz-strip side right" aria-hidden="true"></div>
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
        min-height: 100%;
        padding: 1rem clamp(1.5rem, 4vw, 3rem) 0.4rem;
        box-sizing: border-box;
      }
      .bubble {
        --tx: 0px;
        --ty: 0px;
        --br: 36px;
        position: relative;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: min(78vw, 760px);
        min-height: clamp(8rem, 24vh, 13.5rem);
        padding: clamp(1.4rem, 3.5vw, 2.6rem) clamp(1.8rem, 5vw, 4rem);
        border-radius: var(--br);
        border: 4px solid #a855f7;
        background:
          radial-gradient(circle at 30% 25%, rgba(168, 85, 247, 0.28), transparent 55%),
          rgba(10, 6, 18, 0.92);
        box-shadow:
          0 0 0 1px rgba(168, 85, 247, 0.25),
          0 0 40px rgba(168, 85, 247, 0.4),
          inset 0 1px 0 rgba(255, 255, 255, 0.08);
        cursor: grab;
        user-select: none;
        transform-origin: center center;
        transform: translate3d(var(--tx), var(--ty), 0);
        transition: box-shadow 0.3s ease, border-color 0.3s ease;
        will-change: transform, border-radius;
        touch-action: none;
      }
      .bubble:hover {
        border-color: #c084fc;
        box-shadow:
          0 0 0 1px rgba(192, 132, 252, 0.45),
          0 0 48px rgba(168, 85, 247, 0.55),
          inset 0 1px 0 rgba(255, 255, 255, 0.12);
      }
      .bubble:active { cursor: grabbing; }
      .title {
        margin: 0;
        font-family: Syne, sans-serif;
        font-size: clamp(3.4rem, 11vw, 7.2rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        line-height: 1;
        color: #1e3a8a;
        text-shadow: 0 0 22px rgba(30, 58, 138, 0.4);
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.02em;
        pointer-events: none;
      }
      .title span {
        display: inline-block;
        transform: scale(var(--mag, 1));
        transform-origin: center bottom;
        transition: transform 0.12s ease-out;
        will-change: transform;
      }
    </style>
    <div class="wrap">
      <button class="bubble" id="bubble" type="button" aria-label="Senzer">
        <p class="title" id="title"></p>
      </button>
    </div>
    <script>
      const bubble = document.getElementById("bubble");
      const title = document.getElementById("title");
      const MAX = 14;
      let tx = 0, ty = 0;
      let targetX = 0, targetY = 0;
      let hovering = false;

      const letters = "Senzer".split("").map((ch) => {
        const span = document.createElement("span");
        span.textContent = ch;
        title.appendChild(span);
        return span;
      });

      const clamp = (v, m) => Math.max(-m, Math.min(m, v));

      const setLiquid = (x, y) => {
        const nx = x / MAX;
        const ny = y / MAX;
        // Soft square that flexes a little when shoved
        const base = 36;
        const tl = Math.round(base - nx * 10 - ny * 10);
        const tr = Math.round(base + nx * 10 - ny * 10);
        const br = Math.round(base + nx * 10 + ny * 10);
        const bl = Math.round(base - nx * 10 + ny * 10);
        bubble.style.setProperty(
          "--br",
          `${Math.max(22, tl)}px ${Math.max(22, tr)}px ${Math.max(22, br)}px ${Math.max(22, bl)}px`
        );
      };

      const magnifyAt = (clientX) => {
        letters.forEach((span) => {
          const r = span.getBoundingClientRect();
          const mid = r.left + r.width / 2;
          const dist = Math.abs(clientX - mid);
          const mag = 1 + Math.max(0, 1 - dist / 70) * 0.38;
          span.style.setProperty("--mag", mag.toFixed(3));
        });
      };

      const resetMagnify = () => {
        letters.forEach((span) => span.style.setProperty("--mag", "1"));
      };

      bubble.addEventListener("pointerenter", () => { hovering = true; });
      bubble.addEventListener("pointerleave", () => {
        hovering = false;
        targetX = 0;
        targetY = 0;
        resetMagnify();
      });
      bubble.addEventListener("pointermove", (e) => {
        if (!hovering) return;
        const r = bubble.getBoundingClientRect();
        const cx = r.left + r.width / 2;
        const cy = r.top + r.height / 2;
        // Shove away from the cursor a little, like pressing into liquid
        const dx = (e.clientX - cx) / (r.width * 0.5);
        const dy = (e.clientY - cy) / (r.height * 0.5);
        targetX = clamp(dx * MAX * 0.55, MAX);
        targetY = clamp(dy * MAX * 0.55, MAX);
        magnifyAt(e.clientX);
      });

      const tick = () => {
        const ease = hovering ? 0.16 : 0.12;
        tx += (targetX - tx) * ease;
        ty += (targetY - ty) * ease;
        if (!hovering) {
          tx *= 0.9;
          ty *= 0.9;
          if (Math.abs(tx) < 0.05) tx = 0;
          if (Math.abs(ty) < 0.05) ty = 0;
        }
        bubble.style.setProperty("--tx", tx.toFixed(2) + "px");
        bubble.style.setProperty("--ty", ty.toFixed(2) + "px");
        setLiquid(tx, ty);
        requestAnimationFrame(tick);
      };
      tick();
    </script>
    """,
    height=340,
    scrolling=False,
)

components.html(
    """
    <link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
      html, body {
        margin: 0;
        background: transparent;
        overflow: hidden;
        font-family: Manrope, system-ui, sans-serif;
        color: #e2e8f0;
      }
      .info {
        max-width: 52rem;
        margin: 0 auto;
        padding: 0.15rem 0.5rem 0.5rem;
        box-sizing: border-box;
        width: 100%;
      }
      .kicker {
        display: inline-block;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: #c084fc;
        margin: 0 0 0.7rem;
      }
      .heading {
        font-family: Syne, sans-serif;
        font-size: clamp(1.55rem, 3.2vw, 2.1rem);
        font-weight: 800;
        letter-spacing: -0.03em;
        color: #f8fafc;
        margin: 0 0 0.75rem;
        line-height: 1.2;
      }
      .copy {
        margin: 0 0 1.1rem;
        color: #cbd5e1;
        font-size: 1.05rem;
        line-height: 1.7;
        max-width: 44rem;
      }
      .grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.85rem;
      }
      .card {
        background: rgba(168, 85, 247, 0.08);
        border: 1px solid rgba(168, 85, 247, 0.35);
        border-radius: 16px;
        padding: 1.05rem 1.1rem;
        min-width: 0;
      }
      .card h3 {
        font-family: Syne, sans-serif;
        font-size: 1.05rem;
        font-weight: 700;
        color: #e9d5ff;
        margin: 0 0 0.4rem;
        letter-spacing: -0.02em;
      }
      .card p {
        margin: 0;
        color: #94a3b8;
        font-size: 0.95rem;
        line-height: 1.55;
      }
      .mag .word {
        display: inline;
        white-space: nowrap;
      }
      .mag .letter {
        display: inline-block;
        transform: scale(var(--mag, 1));
        transform-origin: center bottom;
        transition: transform 0.12s ease-out;
      }
      @media (max-width: 800px) {
        .grid { grid-template-columns: 1fr; }
      }
    </style>
    <div class="info" id="info">
      <div class="kicker mag" data-text="Coming as a mobile app"></div>
      <h2 class="heading mag" data-text="Cure boredom with what’s around you"></h2>
      <p class="copy mag" data-text="Senzer helps you figure out where to go and what to do based on where you are right now. Stuck with nothing planned? It points you to nearby places to visit and things to do — alone or with friends. Travel further if you want, to another town, city, country, or continent, but the main focus is your current location and the options around you."></p>
      <div class="grid">
        <div class="card">
          <h3 class="mag" data-text="Where you are"></h3>
          <p class="mag" data-text="Suggestions built around your spot — what’s close, open, and worth doing nearby."></p>
        </div>
        <div class="card">
          <h3 class="mag" data-text="What to do"></h3>
          <p class="mag" data-text="Ideas for hangouts, visits, and plans with friends when boredom hits."></p>
        </div>
        <div class="card">
          <h3 class="mag" data-text="Go further"></h3>
          <p class="mag" data-text="Explore another town, city, country, or continent when you want a bigger change of scene."></p>
        </div>
      </div>
    </div>
    <script>
      const wrap = (el) => {
        const text = (el.dataset.text || "").trim();
        el.textContent = "";
        text.split(" ").forEach((word, i) => {
          if (i > 0) el.appendChild(document.createTextNode(" "));
          const wordEl = document.createElement("span");
          wordEl.className = "word";
          [...word].forEach((ch) => {
            const span = document.createElement("span");
            span.className = "letter";
            span.textContent = ch;
            wordEl.appendChild(span);
          });
          el.appendChild(wordEl);
        });
      };

      document.querySelectorAll(".mag").forEach((el) => {
        wrap(el);
        el.addEventListener("pointermove", (e) => {
          el.querySelectorAll(".letter").forEach((span) => {
            const r = span.getBoundingClientRect();
            const mid = r.left + r.width / 2;
            const dist = Math.abs(e.clientX - mid);
            const mag = 1 + Math.max(0, 1 - dist / 56) * 0.28;
            span.style.setProperty("--mag", mag.toFixed(3));
          });
        });
        el.addEventListener("pointerleave", () => {
          el.querySelectorAll(".letter").forEach((span) => {
            span.style.setProperty("--mag", "1");
          });
        });
      });

      const fit = () => {
        try {
          const h = Math.ceil(document.getElementById("info").getBoundingClientRect().height) + 16;
          if (window.frameElement) window.frameElement.style.height = h + "px";
        } catch (err) {}
      };
      fit();
      new ResizeObserver(fit).observe(document.getElementById("info"));
    </script>
    """,
    height=420,
    scrolling=False,
)
