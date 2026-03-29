"""
data_loader.py — FastF1 race data loader.
Overhauled to extract continuous 1Hz downsampled telemetry instead of single points per lap.
"""

import os
import fastf1
import pandas as pd
import numpy as np
from scipy.interpolate import interp1d

CACHE_DIR = os.path.join(os.path.dirname(__file__), "fastf1_cache")
os.makedirs(CACHE_DIR, exist_ok=True)
fastf1.Cache.enable_cache(CACHE_DIR)

def get_event_schedule(year: int) -> pd.DataFrame:
    schedule = fastf1.get_event_schedule(year)
    races = schedule[schedule["EventFormat"] != "testing"].reset_index(drop=True)
    return races[["RoundNumber", "EventName", "Country", "Location", "EventDate"]]

def load_session(year: int, event_name: str, session_type: str = "R") -> fastf1.core.Session:
    session = fastf1.get_session(year, event_name, session_type)
    session.load(telemetry=True, laps=True, weather=False, messages=False)
    return session

def get_track_coords(session: fastf1.core.Session) -> tuple[np.ndarray, np.ndarray]:
    """Generates a high-res smooth racing line from the fastest lap for the track map."""
    fast_lap = session.laps.pick_fastest()
    tel = fast_lap.get_telemetry()
    return tel["X"].values, tel["Y"].values

def extract_continuous_telemetry(session: fastf1.core.Session) -> pd.DataFrame:
    """
    Extracts total race continuous telemetry, downsampled to 1Hz (1 point per second).
    Massively improves replay smoothness vs per-lap data.
    """
    all_telemetry = []
    laps = session.laps.pick_quicklaps(1.5) # Drop massive outliers
    
    # Calculate Race Start Time (Offset 0)
    if laps.empty: return pd.DataFrame()
    
    for driver in session.drivers:
        drv_laps = laps.pick_driver(driver)
        if drv_laps.empty: continue
            
        try:
            # We use FastF1's built in car_data/pos_data merge
            tel = drv_laps.get_telemetry()
            if tel.empty: continue
                
            # Convert timedelta to total seconds and downsample to ~1Hz (every ~10 rows since orig is 10Hz)
            tel["RaceTimeSeconds"] = tel["SessionTime"].dt.total_seconds()
            
            # Subsample
            tel_sub = tel.iloc[::10].copy()
            
            tel_sub["Driver"] = session.get_driver(driver)["Abbreviation"]
            tel_sub["Compound"] = drv_laps["Compound"].iloc[0] if not drv_laps.empty else "UNKNOWN"
            
            fields = ["Driver", "RaceTimeSeconds", "X", "Y", "Speed", "nGear", "RPM", "Throttle", "Brake", "Compound"]
            available = [f for f in fields if f in tel_sub.columns]
            all_telemetry.append(tel_sub[available])
            
        except Exception as e:
            print(f"Skipping {driver} telemetry: {e}")
            
    if not all_telemetry: return pd.DataFrame()
    final_df = pd.concat(all_telemetry, ignore_index=True)
    final_df = final_df.sort_values("RaceTimeSeconds").reset_index(drop=True)
    return final_df

def get_lap_data(session: fastf1.core.Session) -> pd.DataFrame:
    laps = session.laps.copy()
    laps = laps[laps["LapTime"].notna()].copy()
    laps["LapTimeSeconds"] = laps["LapTime"].dt.total_seconds()
    laps["RaceTimeSeconds"] = laps["SessionTime"].dt.total_seconds()
    laps["PitInLap"] = laps["PitInTime"].notna()
    laps["PitOutLap"] = laps["PitOutTime"].notna()

    cols = ["Driver", "DriverNumber", "LapNumber", "LapTimeSeconds", "RaceTimeSeconds", "Compound", "PitInLap", "PitOutLap", "Position"]
    return laps[cols].reset_index(drop=True)

def get_driver_info(session: fastf1.core.Session) -> dict:
    info = {}
    for drv in session.drivers:
        d = session.get_driver(drv)
        info[d["Abbreviation"]] = {
            "FullName": d.get("FullName", d["Abbreviation"]),
            "TeamName": d.get("TeamName", "Unknown"),
            "TeamColor": "#" + d.get("TeamColor", "ffffff"),
        }
    return info
