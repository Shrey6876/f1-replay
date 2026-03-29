"""
leaderboard.py — F1 Live Leaderboard & Telemetry UI matching Reference Box
"""
import pandas as pd

def build_leaderboard_html(
    telemetry_data: pd.DataFrame, 
    current_time: float,
    highlighted_driver: str | None = None,
) -> str:
    if telemetry_data.empty: return ""
    
    last_idx = telemetry_data[telemetry_data["RaceTimeSeconds"] <= current_time]
    if last_idx.empty: return ""
    
    curr_state = last_idx.groupby("Driver").tail(1).copy()
    curr_state.sort_values("Driver", inplace=True)
    
    html = []
    html.append('<div class="leaderboard-container">')
    
    if highlighted_driver and highlighted_driver in curr_state["Driver"].values:
        drv_data = curr_state[curr_state["Driver"] == highlighted_driver].iloc[0]
        speed = int(drv_data.get("Speed", 0))
        gear = int(drv_data.get("nGear", 0))
        rpm = int(drv_data.get("RPM", 0))
        thr = float(drv_data.get("Throttle", 0))
        brk = float(drv_data.get("Brake", 0))
        box_color = "#00ffff"
        
        html.append(f'<div style="border: 2px solid {box_color}; margin-bottom: 20px; background: #000; width: 100%;">')
        html.append(f'<div style="background: {box_color}; color: #000; padding: 4px 8px; font-weight: bold; font-family: \'Inter\'; font-size: 14px;">')
        html.append(f'Driver: {highlighted_driver}')
        html.append('</div>')
        html.append('<div style="padding: 10px; display: flex; justify-content: space-between; align-items: flex-end;">')
        html.append('<div style="color: #fff; font-family: \'Inter\'; font-size: 14px;">')
        html.append(f'<div>Speed: <span style="font-weight: bold">{speed} km/h</span></div>')
        html.append(f'<div>Gear: {gear}</div>')
        html.append(f'<div>RPM: {rpm}</div>')
        html.append('<div style="color: #888; font-size: 10px; margin-top: 5px;">Throt/Brake % = Bar Heights</div>')
        html.append('</div>')
        html.append('<div style="display: flex; gap: 5px; height: 40px; align-items: flex-end;">')
        html.append('<div style="width: 15px; background: #333; height: 100%; position: relative;">')
        html.append(f'<div style="position: absolute; bottom: 0; width: 100%; background: #00ff00; height: {thr}%;"></div>')
        html.append('</div>')
        html.append('<div style="width: 15px; background: #333; height: 100%; position: relative;">')
        html.append(f'<div style="position: absolute; bottom: 0; width: 100%; background: #ff0000; height: {brk}%;"></div>')
        html.append('</div>')
        html.append('</div>')
        html.append('</div>')
        html.append('</div>')
        
    html.append('<div class="lb-header"><div>Drvs</div><div>Spd</div><div>Gear</div></div>')
    
    for _, row in curr_state.iterrows():
        drv = row["Driver"]
        spd = int(row.get("Speed", 0))
        gr = int(row.get("nGear", 0))
        hl_class = "highlighted" if drv == highlighted_driver else ""
        
        html.append(f'<div class="lb-row {hl_class}">')
        html.append(f'<div class="lb-driver"><span class="drv-code">{drv}</span></div>')
        html.append(f'<div class="lb-laptime" style="text-align:left; color:#ccc;">{spd}</div>')
        html.append(f'<div class="lb-gap" style="text-align:left;">{gr}</div>')
        html.append('</div>')
        
    html.append('</div>')
    return "".join(html)

def get_fastest_lap_driver(lap_data, current_lap):
    return None
def get_driver_stats(lap_data, driver, current_lap):
    return {}
def build_driver_stats_html(driver, stats, info, is_fastest=False):
    return ""    
