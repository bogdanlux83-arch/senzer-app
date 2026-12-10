import base64
from pathlib import Path
from textwrap import dedent

import streamlit as st
import streamlit.components.v1 as components

ASSETS = Path(__file__).resolve().parent / "assets"
LOGO_PATH = ASSETS / "senzer_logo.png"
if not LOGO_PATH.is_file():
    LOGO_PATH = ASSETS / "senzer_logo.jpg"
FAVICON_PATH = ASSETS / "favicon.png"
APPLE_ICON_PATH = ASSETS / "apple-touch-icon.png"


def _b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("ascii") if path.is_file() else ""


def show_html(content: str) -> None:
    st.html(dedent(content).strip())


st.set_page_config(
    page_title="Senzer",
    page_icon=str(LOGO_PATH) if LOGO_PATH.is_file() else "⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

_favicon_b64 = _b64(FAVICON_PATH) or _b64(LOGO_PATH)
_apple_b64 = _b64(APPLE_ICON_PATH) or _b64(LOGO_PATH)
# Public URL Safari can fetch when adding to Home Screen (data: URIs often fail on iOS)
_APPLE_ICON_URL = (
    "https://raw.githubusercontent.com/bogdanlux83-arch/senzer-app/main/assets/apple-touch-icon.png"
)
_FAVICON_URL = (
    "https://raw.githubusercontent.com/bogdanlux83-arch/senzer-app/main/assets/favicon.png"
)

st.markdown(
    dedent(
        f"""
        <link rel="apple-touch-icon" sizes="180x180" href="{_APPLE_ICON_URL}">
        <link rel="icon" type="image/png" sizes="32x32" href="{_FAVICON_URL}">
        <link rel="shortcut icon" href="{_FAVICON_URL}">
        """
    ).strip(),
    unsafe_allow_html=True,
)

components.html(
    f"""
    <script>
      (function () {{
        try {{
          const doc = window.parent.document;
          const head = doc.head;
          const setLink = (rel, href, sizes) => {{
            head.querySelectorAll('link[rel="' + rel + '"]').forEach((n) => n.remove());
            const link = doc.createElement("link");
            link.rel = rel;
            link.href = href;
            if (sizes) link.setAttribute("sizes", sizes);
            head.appendChild(link);
          }};
          setLink("icon", "{_FAVICON_URL}", "32x32");
          setLink("shortcut icon", "{_FAVICON_URL}");
          setLink("apple-touch-icon", "{_APPLE_ICON_URL}", "180x180");
          if ("{_favicon_b64}".length > 32) {{
            setLink("icon", "data:image/png;base64,{_favicon_b64}", "32x32");
          }}
          doc.title = "Senzer";
        }} catch (e) {{}}
      }})();
    </script>
    """,
    height=0,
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
      /* Hide Streamlit chrome so home-screen feels like Senzer */
      #MainMenu, footer, header,
      [data-testid="stToolbar"],
      [data-testid="stDecoration"],
      [data-testid="stStatusWidget"],
      [data-testid="stHeader"],
      [data-testid="stSidebarCollapsedControl"],
      .stDeployButton,
      div[data-testid="stToolbarActions"] {
        display: none !important;
        visibility: hidden !important;
      }
      [data-testid="stAppViewContainer"] > .main {
        padding-top: 0 !important;
      }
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
        height: 8px;
        background:
          linear-gradient(
            90deg,
            rgba(168, 85, 247, 0.08),
            rgba(192, 132, 252, 0.45) 12%,
            rgba(168, 85, 247, 0.28) 28%,
            rgba(216, 180, 254, 0.5) 45%,
            rgba(168, 85, 247, 0.28) 62%,
            rgba(192, 132, 252, 0.45) 78%,
            rgba(168, 85, 247, 0.08)
          );
        box-shadow:
          0 0 10px rgba(168, 85, 247, 0.28),
          0 10px 28px rgba(126, 34, 206, 0.12);
        animation: szStripPulse 5.5s ease-in-out infinite;
      }
      .sz-strip.top::after {
        content: "";
        position: absolute;
        left: 0;
        right: 0;
        top: 0;
        height: 48px;
        background: linear-gradient(180deg, rgba(168, 85, 247, 0.14), transparent 85%);
        filter: blur(14px);
        opacity: 0.55;
      }
      .sz-strip.side {
        top: 0;
        bottom: 0;
        width: 6px;
        background:
          linear-gradient(
            180deg,
            rgba(168, 85, 247, 0.1),
            rgba(192, 132, 252, 0.4) 14%,
            rgba(168, 85, 247, 0.22) 32%,
            rgba(216, 180, 254, 0.42) 50%,
            rgba(168, 85, 247, 0.22) 68%,
            rgba(192, 132, 252, 0.4) 86%,
            rgba(168, 85, 247, 0.1)
          );
        animation: szStripPulse 6.8s ease-in-out infinite;
      }
      .sz-strip.left {
        left: 0;
        box-shadow:
          0 0 10px rgba(168, 85, 247, 0.25),
          12px 0 28px rgba(126, 34, 206, 0.1);
      }
      .sz-strip.right {
        right: 0;
        box-shadow:
          0 0 10px rgba(168, 85, 247, 0.25),
          -12px 0 28px rgba(126, 34, 206, 0.1);
        animation-delay: -2.2s;
      }
      .sz-strip.left::after,
      .sz-strip.right::after {
        content: "";
        position: absolute;
        top: 0;
        bottom: 0;
        width: 40px;
        filter: blur(16px);
        opacity: 0.45;
      }
      .sz-strip.left::after {
        left: 0;
        background: linear-gradient(90deg, rgba(168, 85, 247, 0.18), transparent 90%);
      }
      .sz-strip.right::after {
        right: 0;
        background: linear-gradient(270deg, rgba(168, 85, 247, 0.18), transparent 90%);
      }
      @keyframes szStripPulse {
        0%, 100% { opacity: 0.35; filter: brightness(0.85); }
        50% { opacity: 0.65; filter: brightness(1.02); }
      }
      @media (max-width: 700px) {
        .sz-strip.top { height: 4px; opacity: 0.45; }
        .sz-strip.side { width: 3px; opacity: 0.4; }
        .sz-strip.top::after { height: 28px; opacity: 0.35; }
        .sz-strip.left::after,
        .sz-strip.right::after { width: 22px; opacity: 0.3; }
        .sz-strip.top, .sz-strip.side { animation: none; }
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
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 0.85rem;
        width: 100%;
        min-height: 100%;
        padding: 1rem clamp(1.5rem, 4vw, 3rem) 0.4rem;
        box-sizing: border-box;
      }
      .logo {
        width: 64px;
        height: 64px;
        border-radius: 16px;
        background: #7e22ce;
        display: grid;
        place-items: center;
      }
      .logo span {
        font-family: Syne, sans-serif;
        font-weight: 800;
        font-size: 2rem;
        line-height: 1;
        color: #fff;
        letter-spacing: -0.04em;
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
      <div class="logo" aria-label="Senzer logo">
        <span>S</span>
      </div>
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
    height=400,
    scrolling=False,
)

components.html(
    """
    <link href="https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
      html, body {
        margin: 0;
        background: transparent;
        overflow: visible;
        font-family: Manrope, system-ui, sans-serif;
        color: #e2e8f0;
      }
      .info {
        max-width: 52rem;
        margin: 0 auto;
        padding: 0.15rem 0.75rem 0.75rem;
        box-sizing: border-box;
        width: 100%;
      }
      .kicker {
        display: block;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: #c084fc;
        margin: 0 0 0.7rem;
      }
      .heading {
        font-family: Syne, sans-serif;
        font-size: clamp(1.45rem, 3.2vw, 2.1rem);
        font-weight: 800;
        letter-spacing: -0.03em;
        color: #f8fafc;
        margin: 0 0 0.75rem;
        line-height: 1.25;
        overflow-wrap: anywhere;
      }
      .copy {
        margin: 0 0 1.1rem;
        color: #a8b0bf;
        font-size: 1.02rem;
        line-height: 1.7;
        max-width: 44rem;
      }
      .live {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin: 0 0 1.15rem;
      }
      .pill {
        border: 1px solid rgba(168, 85, 247, 0.28);
        background: rgba(168, 85, 247, 0.06);
        color: #c4b5d9;
        border-radius: 999px;
        padding: 0.45rem 0.85rem;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        white-space: nowrap;
      }
      .pill em {
        font-style: normal;
        color: #e9d5ff;
      }
      .grid {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 0.85rem;
      }
      .card {
        background: rgba(168, 85, 247, 0.05);
        border: 1px solid rgba(168, 85, 247, 0.24);
        border-radius: 16px;
        padding: 1.05rem 1.1rem;
        min-width: 0;
        overflow: hidden;
      }
      .card h3 {
        font-family: Syne, sans-serif;
        font-size: 1.05rem;
        font-weight: 700;
        color: #d8b4fe;
        margin: 0 0 0.45rem;
        letter-spacing: -0.02em;
      }
      .card p {
        margin: 0;
        color: #8b93a3;
        font-size: 0.95rem;
        line-height: 1.55;
        overflow-wrap: break-word;
      }
      .sz-footer {
        margin: 1.75rem 0 0.4rem;
        padding: 1.25rem 0.35rem 1.4rem;
        border-top: 1px solid rgba(168, 85, 247, 0.22);
        text-align: center;
        color: #7b8494;
        font-size: 0.86rem;
        line-height: 1.65;
        clear: both;
      }
      .sz-footer strong {
        color: #c4b5d9;
        font-weight: 700;
        letter-spacing: 0.04em;
      }
      .sz-footer a {
        color: #a78bfa;
        text-decoration: none;
        margin: 0 0.45rem;
      }
      .sz-footer .sz-foot-links { margin: 0.55rem 0 0.35rem; }
      .sz-footer .sz-foot-note {
        margin: 0;
        font-size: 0.78rem;
        color: #64748b;
      }
      .sz-legal {
        margin-top: 1rem;
        text-align: left;
        max-width: 40rem;
        margin-left: auto;
        margin-right: auto;
      }
      .sz-legal + .sz-legal { margin-top: 0.85rem; }
      .sz-legal p.title {
        margin: 0 0 0.35rem;
        color: #c4b5d9;
        font-weight: 700;
        font-size: 0.86rem;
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
      @media (max-width: 800px), (hover: none) {
        .grid {
          grid-template-columns: 1fr;
          gap: 0.7rem;
        }
        .info { padding: 0.1rem 0.35rem 0.8rem; }
        .heading {
          font-size: 1.35rem;
          color: #e2e8f0;
        }
        .kicker {
          color: #a78bfa;
          letter-spacing: 0.1em;
          font-size: 0.72rem;
        }
        .copy {
          color: #94a3b8;
          font-size: 0.95rem;
          line-height: 1.6;
          margin-bottom: 0.9rem;
        }
        .card {
          padding: 0.95rem 1rem;
          border-radius: 14px;
        }
        .card h3 { font-size: 1rem; margin-bottom: 0.35rem; }
        .card p { font-size: 0.9rem; line-height: 1.5; }
        .sz-footer {
          margin-top: 1.5rem;
          padding-top: 1.1rem;
        }
        /* Keep text steady on phone — no letter jump */
        .mag .word { white-space: normal; }
        .mag .letter {
          display: inline;
          transform: none !important;
          transition: none !important;
        }
      }
    </style>
    <div class="info" id="info">
      <div class="kicker mag" data-text="Bath & Bristol · mobile app coming"></div>
      <h2 class="heading mag" data-text="Cure boredom around Bath and Bristol (for now)"></h2>
      <p class="copy mag" data-text="Senzer helps you figure out where to go and what to do based on where you are. Right now it’s focused on Bath and Bristol — nearby places to visit and things to do alone or with friends when you’re bored."></p>
      <div class="live">
        <div class="pill">TIME <em id="sz-time">--:--</em></div>
        <div class="pill">BATH <em id="sz-bath">--°C</em></div>
        <div class="pill">BRISTOL <em id="sz-bristol">--°C</em></div>
      </div>
      <div class="grid">
        <div class="card">
          <h3 class="mag" data-text="Bath"></h3>
          <p class="mag" data-text="Ideas for where to go and what to do around Bath when you’ve got nothing planned."></p>
        </div>
        <div class="card">
          <h3 class="mag" data-text="Bristol"></h3>
          <p class="mag" data-text="Nearby hangouts, visits, and plans with friends across Bristol."></p>
        </div>
      </div>
      <div class="sz-footer">
        <div><strong>Bath &amp; Bristol for now</strong></div>
        <div class="sz-foot-links">
          <a href="#terms">Terms &amp; Conditions</a>
          ·
          <a href="#privacy">Privacy</a>
        </div>
        <p class="sz-foot-note">
          Copyright © 2026 Senzer. All rights reserved.<br>
          Senzer is a demo product. Features, availability, and coverage may change.
        </p>
        <div class="sz-legal" id="terms">
          <p class="title">Terms &amp; Conditions</p>
          <p class="sz-foot-note">
            By using Senzer you agree that suggestions are for general inspiration only.
            Always check opening times, travel, and safety yourself. Senzer is currently limited to
            Bath and Bristol. We are not responsible for third-party venues, events, or services.
          </p>
        </div>
        <div class="sz-legal" id="privacy">
          <p class="title">Privacy</p>
          <p class="sz-foot-note">
            This demo may show local time and weather for Bath and Bristol.
            Do not enter personal data you would not want stored. A fuller privacy policy will ship with the mobile app.
          </p>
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

      const canMagnify = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
      document.querySelectorAll(".mag").forEach((el) => {
        wrap(el);
        if (!canMagnify) return;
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

      const tickClock = () => {
        const el = document.getElementById("sz-time");
        if (!el) return;
        el.textContent = new Intl.DateTimeFormat("en-GB", {
          timeZone: "Europe/London",
          hour: "2-digit",
          minute: "2-digit",
          second: "2-digit",
          hour12: false,
        }).format(new Date());
      };
      tickClock();
      setInterval(tickClock, 1000);

      const loadTemp = async (id, lat, lon) => {
        const el = document.getElementById(id);
        if (!el) return;
        try {
          const res = await fetch(
            `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&current=temperature_2m&timezone=Europe%2FLondon`
          );
          const data = await res.json();
          const t = data.current && data.current.temperature_2m;
          if (typeof t === "number") el.textContent = t.toFixed(1) + "°C";
        } catch (err) {}
      };
      const refreshTemps = () => {
        loadTemp("sz-bath", 51.3811, -2.3590);
        loadTemp("sz-bristol", 51.4545, -2.5879);
      };
      refreshTemps();
      setInterval(refreshTemps, 10 * 60 * 1000);

      const fit = () => {
        try {
          const info = document.getElementById("info");
          const h = Math.ceil(Math.max(
            info.getBoundingClientRect().height,
            info.scrollHeight,
            document.body.scrollHeight,
            document.documentElement.scrollHeight
          )) + 28;
          if (window.frameElement) {
            window.frameElement.style.height = h + "px";
            window.frameElement.style.minHeight = h + "px";
          }
        } catch (err) {}
      };
      fit();
      requestAnimationFrame(fit);
      setTimeout(fit, 50);
      setTimeout(fit, 250);
      setTimeout(fit, 800);
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
      new ResizeObserver(fit).observe(document.getElementById("info"));
    </script>
    """,
    height=900,
    scrolling=False,
)
