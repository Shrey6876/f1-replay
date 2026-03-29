"""
app.py — Main continuous time based replayer
"""
import time
import math
import streamlit as st
import pandas as pd

from styles import CSS
from data_loader import (
    get_event_schedule,
    load_session,
    get_track_coords,
    extract_continuous_telemetry,
    get_driver_info,
)
from track_canvas import build_track_figure, build_empty_track_figure
from leaderboard import build_leaderboard_html

st.set_page_config(page_title="F1 Telemetry Replay", page_icon="🏎️", layout="wide", initial_sidebar_state="collapsed")
st.markdown(CSS, unsafe_allow_html=True)

def _init_state():
    defaults = {
        "session_loaded": False,
        "session_obj": None,
        "telemetry_data": None,
        "track_x": None,
        "track_y": None,
        "driver_info": {},
        "race_name": "",
        "min_time": 0.0,
        "max_time": 0.0,
        "current_time": 0.0,
        "playing": False,
        "speed": 1.0,  # 1x means 1 real second = 1 sim second. But since Streamlit reruns take ~0.3s, realtime is hard. We do steps.
        "highlighted_driver": None,
        "year": 2023,
        "event_name": None,
        "schedule": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
_init_state()

# TOP BAR
with st.container(border=True):
    cols = st.columns([1.5, 2, 2.5, 1.5, 2])
    with cols[0]:
        st.markdown("""<div class="app-brand" style="margin-top:0.3rem"><span style="font-size:1.6rem">🏎️</span> F1 REPLAY</div>""", unsafe_allow_html=True)
    with cols[1]:
        year = st.selectbox("SEASON", list(range(2018, 2025)), index=list(range(2018, 2025)).index(st.session_state.year))
        if year != st.session_state.year:
            st.session_state.year = year
            st.session_state.schedule = None
            st.session_state.session_loaded = False
            st.rerun()
    with cols[2]:
        if st.session_state.schedule is None:
            try:
                st.session_state.schedule = get_event_schedule(st.session_state.year)
            except:
                st.session_state.schedule = pd.DataFrame(columns=["RoundNumber", "EventName"])
        sched = st.session_state.schedule
        opts = sched["EventName"].tolist() if not sched.empty else []
        selected_event = st.selectbox("GRAND PRIX", opts)
    with cols[3]:
        st.markdown("<div style='margin-top:1.45rem'></div>", unsafe_allow_html=True)
        if st.button("⏳ LOAD RACE", type="primary", use_container_width=True) and selected_event:
            st.session_state.playing = False
            st.session_state.highlighted_driver = None
            with st.spinner(f"Loading {selected_event} continuous telemetry (This takes 30-60s)..."):
                try:
                    sess = load_session(st.session_state.year, selected_event)
                    tx, ty = get_track_coords(sess)
                    telemetry = extract_continuous_telemetry(sess)
                    
                    if telemetry.empty:
                        st.error("No telemetry data found for this session.")
                    else:
                        st.session_state.session_obj = sess
                        st.session_state.track_x = tx
                        st.session_state.track_y = ty
                        st.session_state.telemetry_data = telemetry
                        st.session_state.driver_info = get_driver_info(sess)
                        st.session_state.min_time = float(telemetry["RaceTimeSeconds"].min())
                        st.session_state.max_time = float(telemetry["RaceTimeSeconds"].max())
                        st.session_state.current_time = st.session_state.min_time
                        st.session_state.race_name = selected_event
                        st.session_state.session_loaded = True
                        # Auto highlight leader or first driver
                        st.session_state.highlighted_driver = telemetry["Driver"].iloc[0]
                        st.success(f"Loaded {len(telemetry)} telemetry points.")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
    with cols[4]:
        if st.session_state.session_loaded:
            t = st.session_state.current_time - st.session_state.min_time
            m, s = divmod(int(t), 60)
            h, m = divmod(m, 60)
            timestr = f"{h:02d}:{m:02d}:{s:02d}"
            state = "LIVE" if st.session_state.playing else "PAUSED"
            st.markdown(f"<div class='status-panel'><div class='lap-display'>T+ {timestr}</div><div class='live-indicator playing'>{state}</div></div>", unsafe_allow_html=True)


main_cols = st.columns([7, 3], gap="large")

with main_cols[0]:
    with st.container(border=True, height=800):
        if st.session_state.session_loaded:
            pc = st.columns([1, 1, 6, 2])
            with pc[0]:
                if st.session_state.playing:
                    if st.button("⏸ PAUSE"): st.session_state.playing = False; st.rerun()
                else:
                    if st.button("▶ PLAY"): st.session_state.playing = True; st.rerun()
            with pc[1]:
                if st.button("⏮ REWIND"): st.session_state.current_time = st.session_state.min_time; st.session_state.playing = False; st.rerun()
            with pc[2]:
                new_time = st.slider("TIMELINE", min_value=float(st.session_state.min_time), max_value=float(st.session_state.max_time), value=float(st.session_state.current_time), label_visibility="collapsed")
                if abs(new_time - st.session_state.current_time) > 1.0:
                    st.session_state.current_time = new_time
                    st.session_state.playing = False
            with pc[3]:
                st.session_state.speed = st.selectbox("SPD", [1, 5, 10, 30], index=[1, 5, 10, 30].index(st.session_state.speed), format_func=lambda x: f"{x}x (Skip)", label_visibility="collapsed")
            
            # Filter telemetry to Current Time slice (T-2s to T) to show instant positions
            curr_t = st.session_state.current_time
            telemetry = st.session_state.telemetry_data
            slice_df = telemetry[(telemetry["RaceTimeSeconds"] > curr_t - 2) & (telemetry["RaceTimeSeconds"] <= curr_t)]
            
            # Take exact latest position for each driver in this 2s window
            if not slice_df.empty:
                instant_pos = slice_df.groupby("Driver").tail(1)
            else:
                instant_pos = pd.DataFrame()
                
            fig = build_track_figure(st.session_state.track_x, st.session_state.track_y, instant_pos, st.session_state.highlighted_driver)
            event = st.plotly_chart(fig, use_container_width=True, on_select="rerun")
            
            if event and hasattr(event, "selection") and event.selection:
                pts = event.selection.get("points", [])
                if pts:
                    c = pts[0].get("trace_name", "")
                    if c:
                        st.session_state.highlighted_driver = c
                        st.rerun()
        else:
            st.plotly_chart(build_empty_track_figure(), use_container_width=True)

with main_cols[1]:
    with st.container(border=True, height=800):
        if st.session_state.session_loaded:
            st.markdown("<div class='section-label'>LIVE TELEMETRY</div>", unsafe_allow_html=True)
            
            drivers = sorted(st.session_state.telemetry_data["Driver"].unique())
            sel = st.selectbox("SELECT DRIVER", options=["— NONE —"] + drivers, index=(["— NONE —"] + drivers).index(st.session_state.highlighted_driver) if st.session_state.highlighted_driver in drivers else 0, label_visibility="collapsed")
            if sel != "— NONE —" and sel != st.session_state.highlighted_driver:
                st.session_state.highlighted_driver = sel
                st.rerun()
                
            html = build_leaderboard_html(st.session_state.telemetry_data, st.session_state.current_time, st.session_state.highlighted_driver)
            st.markdown(html, unsafe_allow_html=True)
        else:
            st.markdown("<div style='text-align:center; padding:4rem; color:#444;'>SYSTEM OFFLINE</div>", unsafe_allow_html=True)

if st.session_state.playing and st.session_state.session_loaded:
    # Auto loop. 
    # Streamlit rerun cycle approx 0.4s. speed=5x means +2 seconds per frame.
    time.sleep(0.1)
    st.session_state.current_time += float(st.session_state.speed)
    if st.session_state.current_time > st.session_state.max_time:
        st.session_state.playing = False
        st.session_state.current_time = st.session_state.max_time
    st.rerun()
