"""
styles.py — Inline CSS for the F1 Replay app.
Features:
- Pure black background
- Skeuomorphic (dark glass/metal) bento grid cards via [data-testid="stVerticalBlockBorderWrapper"]
- Smooth hover states & transitions
- Orbitron + Inter typography
"""

CSS = """
<style>
/* ── Fonts ─────────────────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Orbitron:wght@400;600;700;900&display=swap');

/* ── Global reset ─────────────────────────────────────────────────────── */
html, body, [class*="css"], .stApp {
    background-color: #030303 !important;
    background-image: radial-gradient(circle at 50% -20%, #1a0000, #000000 70%);
    color: #ffffff;
    font-family: 'Inter', 'Arial', sans-serif;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
.block-container { padding: 1.5rem 3rem !important; max-width: 1600px !important; }
section[data-testid="stSidebar"] { display: none; }

/* ── Bento Grid Glassmorphism via Streamlit border wrappers ────────────── */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, rgba(20,20,20,0.8), rgba(5,5,5,0.95)) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 16px !important;
    box-shadow: 
        inset 1px 1px 2px rgba(255, 255, 255, 0.05),
        inset -1px -1px 2px rgba(0, 0, 0, 0.5),
        0 8px 24px rgba(0, 0, 0, 0.8) !important;
    padding: 0.5rem !important;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    box-shadow: 
        inset 1px 1px 2px rgba(255, 255, 255, 0.08),
        inset -1px -1px 2px rgba(0, 0, 0, 0.5),
        0 12px 32px rgba(0, 0, 0, 0.9),
        0 0 16px rgba(204, 0, 0, 0.2) !important;
}

[data-testid="stVerticalBlockBorderWrapper"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(204, 0, 0, 0.5), transparent);
    opacity: 0;
    transition: opacity 0.3s ease;
    border-radius: 16px 16px 0 0;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover::before {
    opacity: 1;
}

/* Scrollbars for overflow panels inside Bento boxes */
div[data-testid="stVerticalBlock"] {
    overflow-y: auto !important;
}
::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}
::-webkit-scrollbar-track {
    background: rgba(0,0,0,0.3);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.1);
    border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
    background: rgba(204,0,0,0.4);
}

.app-brand {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.2rem;
    font-weight: 900;
    color: #cc0000;
    text-shadow: 0 0 10px rgba(204, 0, 0, 0.5);
    letter-spacing: 0.15em;
    text-transform: uppercase;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

.section-label {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    color: #cc0000;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.section-label::before {
    content: '';
    display: block;
    width: 6px;
    height: 6px;
    background: #cc0000;
    border-radius: 50%;
    box-shadow: 0 0 8px #cc0000;
}

/* ── Leaderboard ──────────────────────────────────────────────────────── */
.leaderboard-container {
    width: 100%;
    font-family: 'Inter', sans-serif;
    background: transparent;
}

.lb-header {
    display: grid;
    grid-template-columns: 2rem 1fr 2.5rem 4.5rem 5rem;
    gap: 0.5rem;
    padding: 0.5rem 0.8rem;
    border-bottom: 1px solid #222;
    font-size: 0.55rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    color: #666;
    text-transform: uppercase;
    font-family: 'Orbitron', sans-serif;
}

.lb-row {
    display: grid;
    grid-template-columns: 2rem 1fr 2.5rem 4.5rem 5rem;
    gap: 0.5rem;
    padding: 0.6rem 0.8rem;
    border-bottom: 1px solid rgba(255,255,255,0.03);
    align-items: center;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    border-radius: 6px;
    margin: 2px 0;
}

.lb-row:hover {
    background: rgba(255,255,255,0.04);
    transform: translateX(4px);
    box-shadow: -2px 0 0 #444;
}

.lb-row.highlighted {
    background: linear-gradient(90deg, rgba(204,0,0,0.15), transparent);
    box-shadow: -3px 0 0 #cc0000;
    border-bottom: none;
}

.lb-row.fl-row {
    background: linear-gradient(90deg, rgba(168,85,247,0.1), transparent);
    box-shadow: -2px 0 0 #a855f7;
}

.lb-pos {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.85rem;
    font-weight: 700;
    text-align: center;
    text-shadow: 0 1px 2px rgba(0,0,0,0.8);
}

.lb-driver {
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.drv-code {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.8rem;
    font-weight: 600;
    color: #fff;
    letter-spacing: 0.05em;
}

.lb-compound { display: flex; justify-content: center; }
.comp-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 1.4rem;
    height: 1.4rem;
    border-radius: 50%;
    font-size: 0.6rem;
    font-weight: 700;
    font-family: 'Orbitron', sans-serif;
    text-shadow: 0 1px 1px rgba(0,0,0,0.5);
    box-shadow: inset 0 2px 4px rgba(255,255,255,0.3), 0 2px 4px rgba(0,0,0,0.5);
}
.comp-soft         { background: radial-gradient(circle at 30% 30%, #ff3355, #cc0000); color: #fff; }
.comp-medium       { background: radial-gradient(circle at 30% 30%, #ffeb66, #e6c200); color: #000; text-shadow: none; }
.comp-hard         { background: radial-gradient(circle at 30% 30%, #ffffff, #cccccc); color: #000; text-shadow: none; }
.comp-intermediate { background: radial-gradient(circle at 30% 30%, #4dd25f, #2e993b); color: #fff; }
.comp-wet          { background: radial-gradient(circle at 30% 30%, #3385ff, #0052cc); color: #fff; }
.comp-unknown      { background: radial-gradient(circle at 30% 30%, #555555, #222222); color: #aaa; border: 1px solid #444; }

.lb-gap {
    font-size: 0.75rem;
    color: #999;
    font-variant-numeric: tabular-nums;
    text-align: right;
    font-weight: 500;
}
.gap-leader { color: #ffd600; font-family: 'Orbitron', sans-serif; font-size: 0.6rem; letter-spacing: 0.1em; }

.lb-laptime {
    font-size: 0.75rem;
    color: #777;
    font-variant-numeric: tabular-nums;
    text-align: right;
    font-family: 'Orbitron', monospace;
}
.fl-time { color: #d8b4fe; font-weight: 700; text-shadow: 0 0 8px rgba(168,85,247,0.4); }

/* ── Badges ───────────────────────────────────────────────────────────── */
.badge {
    display: inline-block;
    padding: 0.15rem 0.4rem;
    border-radius: 4px;
    font-size: 0.5rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    box-shadow: inset 0 1px 1px rgba(255,255,255,0.1);
}
.badge-pit    { background: linear-gradient(145deg, #1a1500, #332100); color: #ffb400; border: 1px solid #ffb40040; }
.badge-green  { background: linear-gradient(145deg, #001a0a, #003314); color: #00c850; border: 1px solid #00c85040; }
.badge-purple { background: linear-gradient(145deg, #180033, #300066); color: #d8b4fe; border: 1px solid #a855f740; }

/* ── Driver Stats Skeuomorphic Panel ───────────────────────────────────── */
.stats-card {
    background: linear-gradient(145deg, rgba(30,30,30,0.5), rgba(10,10,10,0.8));
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.05);
    padding: 1.2rem;
    box-shadow: inset 0 1px 2px rgba(255,255,255,0.05), inset 0 -2px 4px rgba(0,0,0,0.6);
    margin-top: 1rem;
}
.stats-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    border-bottom: 1px solid #1a1a1a;
    padding-bottom: 0.8rem;
    margin-bottom: 0.8rem;
}
.stats-driver-code {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    color: #fff;
    line-height: 1;
    text-shadow: 0 2px 4px rgba(0,0,0,0.5);
}
.stats-driver-name {
    font-size: 0.75rem;
    color: #aaa;
    margin-top: 0.2rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.stats-team {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.6rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-top: 0.4rem;
}
.stats-badges {
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 0.4rem;
}

.stats-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.8rem;
}
.stat-cell {
    background: rgba(0,0,0,0.4);
    border-radius: 8px;
    padding: 0.6rem;
    border: 1px solid #141414;
    box-shadow: inset 0 2px 4px rgba(0,0,0,0.3);
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.stat-label {
    font-size: 0.55rem;
    color: #666;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    font-weight: 600;
    margin-bottom: 0.3rem;
}
.stat-value {
    font-family: 'Orbitron', monospace;
    font-size: 0.9rem;
    color: #eee;
    font-weight: 600;
}
.stat-value.muted { color: #888; }
.stat-value.pos-val { color: #fff; font-size: 1.1rem; }

/* ── Streamlit widget overrides for pure black / red premium feel ─────── */
.stSelectbox > div > div, 
.stTextInput > div > div input {
    background: linear-gradient(180deg, #141414, #0a0a0a) !important;
    border: 1px solid #222 !important;
    border-bottom: 2px solid #111 !important;
    border-radius: 8px !important;
    color: #fff !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.8rem !important;
    box-shadow: inset 0 2px 4px rgba(0,0,0,0.5);
    transition: all 0.2s ease;
}
.stSelectbox > div > div:hover {
    border-color: #444 !important;
}
.stSelectbox > div > div:focus-within {
    border-color: #cc0000 !important;
    box-shadow: inset 0 2px 4px rgba(0,0,0,0.5), 0 0 8px rgba(204,0,0,0.2) !important;
}

.stSelectbox label, .stSlider label {
    color: #666 !important;
    font-size: 0.6rem !important;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    margin-bottom: 0.3rem !important;
}

div[data-testid="stSlider"] > div {
    accent-color: #cc0000;
}
div[data-testid="stSliderThumb"] {
    background: #cc0000 !important;
    box-shadow: 0 0 10px rgba(204,0,0,0.6) !important;
    border: 2px solid #fff !important;
    width: 20px !important;
    height: 20px !important;
}
div[data-testid="stSliderTrack"] {
    background: #222 !important;
    height: 6px !important;
}
div[data-testid="stSliderTickBar"] { display: none; }

/* Buttons */
.stButton > button {
    background: linear-gradient(180deg, #1a1a1a, #0d0d0d) !important;
    border: 1px solid #222 !important;
    color: #aaa !important;
    border-radius: 8px !important;
    font-family: 'Orbitron', sans-serif !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    padding: 0.5rem 1.2rem !important;
    box-shadow: 0 4px 6px rgba(0,0,0,0.5), inset 0 1px 1px rgba(255,255,255,0.05) !important;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
}
.stButton > button:hover {
    background: linear-gradient(180deg, #222, #141414) !important;
    color: #fff !important;
    border-color: #444 !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 12px rgba(0,0,0,0.8), inset 0 1px 1px rgba(255,255,255,0.1) !important;
}
.stButton > button:active {
    transform: translateY(1px);
    box-shadow: inset 0 4px 8px rgba(0,0,0,0.8) !important;
}

/* Primary Load Button */
[data-testid="stBaseButton-primary"] button, button[kind="primary"] {
    background: radial-gradient(circle at top, #e60000, #990000) !important;
    border: 1px solid #ff3333 !important;
    border-bottom: 2px solid #660000 !important;
    color: #fff !important;
    text-shadow: 0 2px 4px rgba(0,0,0,0.5) !important;
    box-shadow: 0 4px 12px rgba(204,0,0,0.4), inset 0 1px 2px rgba(255,255,255,0.3) !important;
}
[data-testid="stBaseButton-primary"] button:hover, button[kind="primary"]:hover {
    background: radial-gradient(circle at top, #ff1a1a, #b30000) !important;
    box-shadow: 0 6px 16px rgba(204,0,0,0.6), inset 0 1px 2px rgba(255,255,255,0.4) !important;
    border-color: #cc0000 !important;
}

/* Status Panel */
.status-panel {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 100%;
    padding: 0.5rem;
}
.lap-display {
    font-family: 'Orbitron', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #fff;
    line-height: 1;
    text-shadow: 0 2px 10px rgba(255,255,255,0.2);
}
.lap-total {
    font-size: 0.65rem;
    color: #666;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    margin-top: 0.2rem;
}
.live-indicator {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    margin-top: 0.6rem;
}
.live-indicator.playing { color: #00c850; text-shadow: 0 0 8px rgba(0,200,80,0.5); }
.live-indicator.paused { color: #666; }
.live-dot { width: 6px; height: 6px; border-radius: 50%; }
.live-dot.playing { background: #00c850; box-shadow: 0 0 6px #00c850; animation: pulse 1.5s infinite; }
.live-dot.paused { background: #444; }

@keyframes pulse {
    0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0,200,80, 0.7); }
    70% { transform: scale(1.1); box-shadow: 0 0 0 6px rgba(0,200,80, 0); }
    100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0,200,80, 0); }
}

/* ── Divider ──────────────────────────────────────────────────────────── */
hr { border-color: rgba(255,255,255,0.05) !important; margin: 1.5rem 0 !important; }

/* Style tweaks for Streamlit elements */
.stMarkdown { overflow-y: visible !important; }
</style>
"""
