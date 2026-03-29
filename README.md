<p align="center">
  <img src="https://img.shields.io/badge/🏎️_F1-REPLAY-cc0000?style=for-the-badge&labelColor=000000&logo=data:image/svg+xml;base64,PHN2ZyBoZWlnaHQ9IjI0IiB3aWR0aD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cGF0aCBkPSJNMTIgMkM2LjQ4IDIgMiA2LjQ4IDIgMTJzNC40OCAxMCAxMCAxMCAxMC00LjQ4IDEwLTEwUzE3LjUyIDIgMTIgMnptMCA1YzEuMzggMCAyLjUgMS4xMiAyLjUgMi41UzEzLjM4IDEyIDEyIDEyIDkuNSAxMC44OCA5LjUgOS41IDEwLjYyIDcgMTIgN3oiIGZpbGw9IiNjYzAwMDAiLz48L3N2Zz4=&logoColor=cc0000" alt="F1 Replay Banner" />
</p>

<h1 align="center">
  <code>F1 REPLAY</code>
</h1>

<p align="center">
  <strong>Real-time Formula 1 telemetry replay engine built with Streamlit &amp; FastF1</strong>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://streamlit.io"><img src="https://img.shields.io/badge/streamlit-1.38+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" /></a>
  <a href="https://docs.fastf1.dev"><img src="https://img.shields.io/badge/FastF1-3.3+-00d2ff?style=flat-square" alt="FastF1" /></a>
  <a href="https://plotly.com/python/"><img src="https://img.shields.io/badge/plotly-5.20+-3F4F75?style=flat-square&logo=plotly&logoColor=white" alt="Plotly" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License" /></a>
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#%EF%B8%8F-quickstart">Quickstart</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-deployment">Deployment</a> •
  <a href="#-contributing">Contributing</a>
</p>

---

## ✨ Features

<table>
  <tr>
    <td width="50%">
      <h3>🗺️ Live Track Map</h3>
      <p>Interactive circuit visualization with real-time car positions rendered via Plotly. Click any driver marker to highlight and inspect telemetry.</p>
    </td>
    <td width="50%">
      <h3>📊 Telemetry Dashboard</h3>
      <p>Live speed, gear, RPM, throttle, and brake data with animated bar indicators for the selected driver.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>⏱️ Time-Based Replay</h3>
      <p>Continuous 1Hz replay engine with play/pause, rewind, timeline scrubbing, and adjustable speed (1x-30x).</p>
    </td>
    <td width="50%">
      <h3>📋 Live Leaderboard</h3>
      <p>Real-time driver standings with speed and gear data, sorted and highlighted as the race progresses.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>🎨 Premium Dark UI</h3>
      <p>Glassmorphism bento-grid layout with Orbitron typography, F1-red accents, smooth animations, and skeuomorphic controls.</p>
    </td>
    <td width="50%">
      <h3>📅 Historical Data</h3>
      <p>Access any race from <strong>2018–2024</strong> via the FastF1 API. Select season → Grand Prix → Load to replay.</p>
    </td>
  </tr>
</table>

---

## ⚡️ Quickstart

### Prerequisites

- **Python 3.10+**
- **pip** (or **uv** / **conda**)

### Installation

```bash
# Clone the repository
git clone https://github.com/Shrey6876/f1-replay.git
cd f1-replay

# Create a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt
```

### Launch

```bash
streamlit run app.py
```

The app opens at [`http://localhost:8501`](http://localhost:8501). Select a season, pick a Grand Prix, and hit **⏳ LOAD RACE**.

> [!NOTE]
> First load for any race takes **30–60 seconds** as FastF1 downloads and caches telemetry data. Subsequent loads are near-instant.

---

## 🏗 Architecture

```
f1-replay/
├── app.py              # Main Streamlit entry point & replay loop
├── data_loader.py      # FastF1 session loading & telemetry extraction
├── track_canvas.py     # Plotly track map renderer
├── leaderboard.py      # HTML leaderboard & telemetry card builder
├── styles.py           # Full CSS design system (glassmorphism + skeuomorphic)
├── requirements.txt    # Python dependencies
└── .streamlit/
    └── config.toml     # Streamlit theme configuration
```

### Data Pipeline

```mermaid
flowchart LR
    A[FastF1 API] -->|Session + Telemetry| B[data_loader.py]
    B -->|1Hz Downsampled DataFrame| C[app.py]
    C -->|Track X/Y coords| D[track_canvas.py]
    C -->|Telemetry slice at time T| E[leaderboard.py]
    D -->|Plotly Figure| F[🖥️ Track Map]
    E -->|HTML| G[📋 Leaderboard]
    C -->|Replay loop at speed Nx| C
```

### How the Replay Works

| Step | Description |
|------|-------------|
| **1. Load** | `data_loader.py` fetches session data via FastF1, extracts continuous telemetry, and downsamples to 1Hz |
| **2. Slice** | At each frame, `app.py` filters telemetry to a 2-second window ending at `current_time` |
| **3. Render** | `track_canvas.py` plots the circuit outline + driver positions; `leaderboard.py` builds the stats panel |
| **4. Advance** | The replay loop increments `current_time` by the selected speed multiplier and triggers a Streamlit rerun |

---

## 🚀 Deployment

### Streamlit Community Cloud (Recommended)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New app"** → Select this repo → Set `app.py` as the main file
4. Deploy 🎉

### Docker

```bash
docker build -t f1-replay .
docker run -p 8501:8501 f1-replay
```

### Other Platforms

| Platform | Compatible | Notes |
|----------|:----------:|-------|
| Streamlit Cloud | ✅ | Zero-config, recommended |
| Railway | ✅ | Add `Procfile`: `web: streamlit run app.py --server.port $PORT` |
| Render | ✅ | Use Docker or Python buildpack |
| Google Cloud Run | ✅ | Containerize with Dockerfile |
| Hugging Face Spaces | ✅ | Set SDK to Streamlit |

---

## ⚙️ Configuration

### Streamlit Theme

The app ships with a custom dark theme in `.streamlit/config.toml`:

```toml
[theme]
base = "dark"
backgroundColor = "#000000"
secondaryBackgroundColor = "#0d0d0d"
textColor = "#ffffff"
font = "sans serif"
primaryColor = "#cc0000"
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `FASTF1_CACHE_DIR` | `./fastf1_cache` | Directory for cached session data |

---

## 🤝 Contributing

Contributions are welcome! Please read the [Contributing Guide](CONTRIBUTING.md) before submitting a PR.

1. **Fork** this repository
2. **Create** a feature branch: `git checkout -b feat/amazing-feature`
3. **Commit** your changes: `git commit -m 'feat: add amazing feature'`
4. **Push** to your fork: `git push origin feat/amazing-feature`
5. **Open** a Pull Request

> [!TIP]
> Use [Conventional Commits](https://www.conventionalcommits.org/) for commit messages: `feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `test:`, `chore:`

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **[FastF1](https://docs.fastf1.dev/)** — The incredible open-source F1 telemetry library that makes this possible
- **[Streamlit](https://streamlit.io/)** — For making data apps effortless
- **[Plotly](https://plotly.com/)** — For beautiful interactive visualizations
- **Formula 1** — For the best sport on the planet 🏁

---

<p align="center">
  <sub>Built with ❤️ and a lot of ☕ by <a href="https://github.com/Shrey6876">Shrey Jain</a></sub>
</p>
