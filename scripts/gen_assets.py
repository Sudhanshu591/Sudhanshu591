"""Generate the themed SVG artwork for the Sudhanshu591 profile README.

Usage: python scripts/gen_assets.py assets
Writes <name>-dark.svg and <name>-light.svg for every asset.
"""
import os
import sys
import textwrap
from html import escape

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0b1020", bg2="#141a3a", panel="#10172e", border="#232d52",
                 text="#e6e9f5", muted="#8a93b5", grid="#2a3560",
                 violet="#a78bfa", cyan="#22d3ee", green="#34d399", amber="#fbbf24",
                 pink="#f472b6", blue="#60a5fa", red="#f87171"),
    "light": dict(bg="#ffffff", bg2="#f1f0ff", panel="#fbfcff", border="#dde3f0",
                  text="#0f172a", muted="#5b6478", grid="#d6dcf0",
                  violet="#6d28d9", cyan="#0e7490", green="#047857", amber="#b45309",
                  pink="#be185d", blue="#1d4ed8", red="#dc2626"),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def e(s):
    return escape(s, quote=True)


def write(name, theme, body):
    path = os.path.join(OUT, f"{name}-{theme}.svg")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)


# ───────────────────────────── header ─────────────────────────────
def header(t):
    c = THEMES[t]
    layers = [(860, [110, 170, 230]), (980, [80, 140, 200, 260]), (1100, [140, 200])]
    edges, flows = [], []
    i = 0
    for (x1, ys1), (x2, ys2) in zip(layers, layers[1:]):
        for y1 in ys1:
            for y2 in ys2:
                edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
                flows.append(f'<line class="flow" style="animation-delay:{(i % 7) * 0.35:.2f}s" '
                             f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
                i += 1
    nodes = []
    j = 0
    for x, ys in layers:
        for y in ys:
            nodes.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{c["panel"]}" stroke="{c["violet"]}" stroke-width="2.5"/>'
                         f'<circle class="core" style="animation-delay:{j * 0.25:.2f}s" cx="{x}" cy="{y}" r="5" fill="{c["cyan"]}"/>')
            j += 1
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" role="img" aria-label="Sudhanshu Tamboli, AI/ML Developer">
<style>
.flow{{stroke:{c["cyan"]};stroke-width:2;stroke-dasharray:6 18;opacity:.9;animation:flow 2.4s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-48}}}}
.core{{animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
.cursor{{animation:blink 1.1s step-end infinite}}
@keyframes blink{{50%{{opacity:0}}}}
{REDUCED}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>
<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{c["grid"]}"/></pattern>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{c["text"]}"/><stop offset="1" stop-color="{c["violet"]}"/></linearGradient>
</defs>
<rect width="1200" height="340" rx="28" fill="url(#bg)"/>
<rect width="1200" height="340" rx="28" fill="url(#dots)" opacity=".55"/>
<rect x="1" y="1" width="1198" height="338" rx="27" fill="none" stroke="{c["border"]}" stroke-width="2"/>
<text x="64" y="86" font-family="{MONO}" font-size="22" fill="{c["muted"]}">~/sudhanshu591</text>
<text x="64" y="160" font-family="{SANS}" font-size="68" font-weight="800" fill="url(#name)">Sudhanshu Tamboli</text>
<text x="64" y="214" font-family="{SANS}" font-size="26" font-weight="600" fill="{c["violet"]}">AI/ML Developer  ·  Generative AI  ·  Multimodal AI</text>
<text x="64" y="274" font-family="{MONO}" font-size="22" fill="{c["muted"]}"><tspan fill="{c["green"]}">$</tspan> shipping voice agents, RAG and vision AI<tspan class="cursor" fill="{c["cyan"]}"> █</tspan></text>
<g stroke="{c["violet"]}" stroke-width="1.5" opacity=".28">{"".join(edges)}</g>
<g>{"".join(flows)}</g>
{"".join(nodes)}
</svg>
'''


# ───────────────────────────── voice agent card ─────────────────────────────
def voice(t):
    c = THEMES[t]
    heights = [40, 70, 110, 160, 120, 200, 150, 90, 180, 230, 170, 120,
               210, 140, 240, 180, 110, 160, 200, 130, 90, 140, 80, 50]
    bars = []
    for k, h in enumerate(heights):
        x = 90 + k * 20
        col = c["violet"] if k % 3 else c["cyan"]
        bars.append(f'<rect class="bar" style="animation-delay:{(k % 8) * 0.12:.2f}s" x="{x}" y="{300 - h / 2:.0f}" '
                    f'width="12" height="{h}" rx="6" fill="{col}"/>')
    chips = []
    for k, label in enumerate(["STT", "RAG", "LLM", "TTS"]):
        x = 70 + k * 140
        chips.append(f'<rect x="{x}" y="420" width="100" height="48" rx="24" fill="none" stroke="{c["violet"]}" stroke-width="2"/>'
                     f'<text x="{x + 50}" y="452" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="700" fill="{c["text"]}">{label}</text>')
        if k < 3:
            chips.append(f'<text x="{x + 120}" y="452" text-anchor="middle" font-family="{MONO}" font-size="22" fill="{c["muted"]}">→</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 640" role="img" aria-label="Animated voice agent pipeline: speech to text, RAG, LLM, text to speech">
<style>
.bar{{transform-box:fill-box;transform-origin:center;animation:wave 1.3s ease-in-out infinite}}
@keyframes wave{{0%,100%{{transform:scaleY(.35)}}50%{{transform:scaleY(1)}}}}
.live{{animation:pulse 1.6s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:.3}}50%{{opacity:1}}}}
{REDUCED}
</style>
<rect x="1" y="1" width="658" height="638" rx="28" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="2"/>
<circle cx="44" cy="44" r="8" fill="{c["red"]}"/><circle cx="70" cy="44" r="8" fill="{c["amber"]}"/><circle cx="96" cy="44" r="8" fill="{c["green"]}"/>
<text x="330" y="51" text-anchor="middle" font-family="{MONO}" font-size="20" fill="{c["muted"]}">voice_agent.py</text>
<line x1="0" y1="82" x2="660" y2="82" stroke="{c["border"]}" stroke-width="2"/>
<circle class="live" cx="52" cy="136" r="8" fill="{c["green"]}"/>
<text x="70" y="143" font-family="{MONO}" font-size="20" fill="{c["muted"]}">live · listening</text>
{"".join(bars)}
{"".join(chips)}
<text x="330" y="568" text-anchor="middle" font-family="{MONO}" font-size="22" fill="{c["muted"]}">response latency <tspan fill="{c["green"]}" font-weight="700">↓ 30%</tspan></text>
</svg>
'''


# ───────────────────────────── whoami (neofetch) card ─────────────────────────────
WHOAMI = [
    ("role", "AI/ML Developer"),
    ("work", "SDLC Corp, AI Implementation"),
    ("focus", "GenAI · RAG · Agents · Voice AI"),
    ("llm", "LangChain · LangGraph · LlamaIndex"),
    ("vision", "OpenCV · YOLO · Gemini · VLMs"),
    ("stack", "Python · FastAPI · PyTorch · TF"),
    ("data", "PostgreSQL · pgvector · MongoDB"),
    ("cloud", "OCI · AWS · Azure · GCP · Docker"),
    ("edu", "B.Tech, AI & Data Science (2026)"),
    ("certs", "OCI Generative AI Professional"),
    ("research", "2 papers at NCISET 2025"),
]


def whoami(t):
    c = THEMES[t]
    rows = []
    for k, (key, val) in enumerate(WHOAMI):
        y = 150 + k * 38
        rows.append(f'<text x="48" y="{y}" font-family="{MONO}" font-size="24" font-weight="700" fill="{c["violet"]}">{e(key)}</text>'
                    f'<text x="210" y="{y}" font-family="{MONO}" font-size="24" fill="{c["text"]}">{e(val)}</text>')
    swatches = "".join(f'<rect x="{48 + k * 44}" y="566" width="36" height="24" rx="4" fill="{c[col]}"/>'
                       for k, col in enumerate(["red", "amber", "green", "cyan", "blue", "violet", "pink", "muted"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 640" role="img" aria-label="whoami: AI/ML Developer at SDLC Corp working on GenAI, RAG, agents and voice AI">
<rect x="1" y="1" width="938" height="638" rx="28" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="2"/>
<text x="48" y="74" font-family="{MONO}" font-size="28" font-weight="700"><tspan fill="{c["violet"]}">sudhanshu</tspan><tspan fill="{c["muted"]}">@</tspan><tspan fill="{c["cyan"]}">pune</tspan></text>
<text x="48" y="104" font-family="{MONO}" font-size="24" fill="{c["muted"]}">--------------</text>
{"".join(rows)}
{swatches}
</svg>
'''


# ───────────────────────────── project cards ─────────────────────────────
PROJECTS = [
    dict(slug="pharmaask", label="01 / RAG", title="PharmaASK", accent="violet", pill="case study",
         desc="Document-grounded research assistant for pharma: upload, clean, chunk, embed, retrieve, answer with context.",
         metric="+25% retrieval accuracy", chips=["Python", "RAG", "Embeddings", "Streamlit"]),
    dict(slug="medica", label="02 / VISION", title="Medica", accent="cyan", pill="case study",
         desc="Reads X-ray, MRI, CT and ultrasound. Detects modality and regions, extracts findings, checks quality.",
         metric="90%+ accuracy target · <5s per image", chips=["Python", "Gemini 2.0", "Computer Vision"]),
    dict(slug="maitri", label="03 / MULTIMODAL", title="MAITRI", accent="amber", pill="repo ↗",
         desc="AI companion for astronauts. Fuses webcam and mic emotion signals in real time and flags high stress.",
         metric="video + audio emotion fusion", chips=["Python", "FastAPI", "FER", "DialoGPT"]),
    dict(slug="wellbeing", label="04 / AGENTS", title="Well-being Agents", accent="pink", pill="repo ↗",
         desc="AG2 swarm of Assessment, Action and Follow-up agents that turns a check-in into a personal support plan.",
         metric="3-agent swarm orchestration", chips=["Python", "AG2", "AutoGen", "Streamlit"]),
    dict(slug="buildflow", label="05 / SAAS", title="BuildFlow", accent="green", pill="repo ↗",
         desc="Multi-tenant construction platform linking estimating, procurement, field ops and billing in one flow.",
         metric="BOQ to billing, one workflow", chips=["Next.js", "NestJS", "Prisma", "Postgres"]),
    dict(slug="ledger", label="06 / FINTECH", title="Transaction Ledger", accent="blue", pill="live demo ↗",
         desc="REST API for accounts, balances and atomic money transfers, with a React dashboard and real-Postgres tests.",
         metric="atomic transfers, fully tested", chips=["Express 5", "Zod", "Postgres", "React"]),
    dict(slug="meetai", label="07 / AI SAAS", title="MeetAI", accent="violet", pill="repo ↗",
         desc="Meetings platform with AI agents, type-safe end-to-end APIs and a serverless Postgres backend.",
         metric="end-to-end type safety", chips=["Next.js", "tRPC", "Drizzle", "Neon"]),
    dict(slug="more", label="08 / ARCHIVE", title="More on GitHub", accent="cyan", pill="browse ↗",
         desc="Landing pages, client sites and experiments: AMS, Assurio, InnCentral, Murar's Foods, Weather Now and more.",
         metric="16 public repositories", chips=["React", "Next.js", "HTML/CSS", "PHP"]),
]


def card(p, t):
    c = THEMES[t]
    W, H = 800, 460
    acc = c[p["accent"]]
    lines = textwrap.wrap(p["desc"], 44)[:3]
    desc = "".join(f'<text x="48" y="{184 + k * 38}" font-family="{SANS}" font-size="26" fill="{c["muted"]}">{e(l)}</text>'
                   for k, l in enumerate(lines))
    pill_w = len(p["pill"]) * 12 + 36
    chips, x = [], 48
    for ch in p["chips"]:
        w = len(ch) * 12.2 + 32
        if x + w > W - 48:
            break
        chips.append(f'<rect x="{x:.0f}" y="376" width="{w:.0f}" height="40" rx="20" fill="none" stroke="{c["border"]}" stroke-width="2"/>'
                     f'<text x="{x + w / 2:.0f}" y="402" text-anchor="middle" font-family="{MONO}" font-size="20" fill="{c["text"]}">{e(ch)}</text>')
        x += w + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{e(p["title"])}: {e(p["desc"])}">
<defs><radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{acc}" stop-opacity=".28"/><stop offset=".6" stop-color="{acc}" stop-opacity="0"/></radialGradient></defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="{c["panel"]}" stroke="{c["border"]}" stroke-width="2"/>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="28" fill="url(#glow)"/>
<rect x="48" y="40" width="44" height="6" rx="3" fill="{acc}"/>
<text x="48" y="80" font-family="{MONO}" font-size="20" font-weight="700" letter-spacing="2" fill="{acc}">{e(p["label"])}</text>
<rect x="{W - 48 - pill_w}" y="54" width="{pill_w}" height="36" rx="18" fill="{c["bg"]}" stroke="{c["border"]}" stroke-width="2"/>
<text x="{W - 48 - pill_w / 2:.0f}" y="78" text-anchor="middle" font-family="{MONO}" font-size="18" fill="{c["muted"]}">{e(p["pill"])}</text>
<text x="48" y="136" font-family="{SANS}" font-size="42" font-weight="800" fill="{c["text"]}">{e(p["title"])}</text>
{desc}
<text x="48" y="334" font-family="{SANS}" font-size="26" font-weight="700" fill="{acc}">{e(p["metric"])}</text>
{"".join(chips)}
</svg>
'''


# ───────────────────────────── footer ─────────────────────────────
def footer(t):
    c = THEMES[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120" role="img" aria-label="Thanks for stopping by">
<style>.cursor{{animation:blink 1.1s step-end infinite}}@keyframes blink{{50%{{opacity:0}}}}{REDUCED}</style>
<line x1="64" y1="20" x2="1136" y2="20" stroke="{c["border"]}" stroke-width="2"/>
<text x="600" y="80" text-anchor="middle" font-family="{MONO}" font-size="24" fill="{c["muted"]}"><tspan fill="{c["green"]}">$</tspan> echo "thanks for stopping by. let's build something."<tspan class="cursor" fill="{c["cyan"]}"> █</tspan></text>
</svg>
'''


for theme in THEMES:
    write("header", theme, header(theme))
    write("voice", theme, voice(theme))
    write("whoami", theme, whoami(theme))
    write("footer", theme, footer(theme))
    for proj in PROJECTS:
        write(f"card-{proj['slug']}", theme, card(proj, theme))

print("wrote", len(os.listdir(OUT)), "files to", OUT)
