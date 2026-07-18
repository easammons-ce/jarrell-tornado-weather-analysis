import sys
 
import pandas as pd
import matplotlib.pyplot as plt
 
# ==========================================
# STATIONS
# ==========================================
 
stations = {
    "KGRK": "72257603902",
    "KAUS": "72254513904",
    "KACT": "72256013959"
}
 
# Jarrell tornado
TORNADO_START = pd.Timestamp("1997-05-27 15:40")
TORNADO_END   = pd.Timestamp("1997-05-27 15:53")
 
START_TIME = pd.Timestamp("1997-05-27 09:00")
END_TIME   = pd.Timestamp("1997-05-27 21:00")
 
# ==========================================
# NOAA PARSERS
# ==========================================
 
def parse_temp(value):
    try:
        temp = int(str(value).split(",")[0])
 
        if temp == 9999:
            return None
 
        return temp / 10
 
    except Exception:
        return None
 
def parse_pressure(value):
    try:
        pressure = int(str(value).split(",")[0])
 
        if pressure == 99999:
            return None
 
        return pressure / 10
 
    except Exception:
        return None
 
def parse_wind(value):
    try:
        parts = str(value).split(",")
 
        speed = int(parts[3])
 
        if speed == 9999:
            return None
 
        return speed / 10
 
    except Exception:
        return None
 
 
# ==========================================
# LOAD DATA
# ==========================================
 
data = {}
 
for name, station_id in stations.items():
 
    url = (
        f"https://www.ncei.noaa.gov/data/"
        f"global-hourly/access/1997/"
        f"{station_id}.csv"
    )
 
    print(f"Loading {name}")
 
    try:
        df = pd.read_csv(
            url,
            low_memory=False
        )
    except Exception as e:
        print(f"  Failed to load {name}: {e}")
        continue
 
    if "DATE" not in df.columns:
        print(f"  {name}: no DATE column, skipping")
        continue
 
    df["DATE"] = pd.to_datetime(df["DATE"])
 
    df = df[
        (df["DATE"] >= START_TIME) &
        (df["DATE"] <= END_TIME)
    ].copy()
 
    # Dedup: ISD hourly files can have multiple obs per timestamp
    # (METAR + synoptic reports mixed together)
    df = df.sort_values("DATE").drop_duplicates(subset="DATE", keep="first")
 
    if df.empty:
        print(f"  {name}: no rows in time window, skipping")
        continue
 
    df["Temperature_C"] = df["TMP"].apply(parse_temp) if "TMP" in df.columns else None
    df["Dewpoint_C"] = df["DEW"].apply(parse_temp) if "DEW" in df.columns else None
 
    if "SLP" in df.columns:
        df["Pressure_hPa"] = df["SLP"].apply(parse_pressure)
    else:
        df["Pressure_hPa"] = None
 
    df["WindSpeed_mps"] = df["WND"].apply(parse_wind) if "WND" in df.columns else None
 
    data[name] = df
 
if not data:
    print("No station data loaded successfully. Exiting.")
    sys.exit(1)
 
# ==========================================
# SUMMARY
# ==========================================
 
print("\n--- SUMMARY ---")
 
for station, df in data.items():
 
    print(f"\n{station}")
 
    if df["Temperature_C"].notna().any():
        print("Max Temp:", round(df["Temperature_C"].max(), 1))
        print("Min Temp:", round(df["Temperature_C"].min(), 1))
        print("Avg Temp:", round(df["Temperature_C"].mean(), 1))
    else:
        print("No valid temperature data")
 
# ==========================================
# PLOTS
# ==========================================
 
fig, axes = plt.subplots(
    4,
    1,
    figsize=(14, 12),
    sharex=True
)
 
variables = [
    ("Temperature_C", "Temperature (\u00b0C)"),
    ("Dewpoint_C", "Dew Point (\u00b0C)"),
    ("Pressure_hPa", "Pressure (hPa)"),
    ("WindSpeed_mps", "Wind Speed (m/s)")
]
 
for ax, (column, label) in zip(axes, variables):
 
    for station, df in data.items():
 
        if column in df.columns and df[column].notna().any():
 
            ax.plot(
                df["DATE"],
                df[column],
                marker="o",
                label=station
            )
 
    ax.axvline(
        TORNADO_START,
        color="red",
        linestyle="--"
    )
 
    ax.axvline(
        TORNADO_END,
        color="orange",
        linestyle="--"
    )
 
    ax.set_ylabel(label)
    ax.grid(True)
 
axes[0].set_title(
    "Jarrell Tornado Weather Analysis\n"
    "May 27, 1997"
)
 
axes[-1].legend()
 
plt.tight_layout()
 
plt.savefig(
    "jarrell_analysis.png",
    dpi=300
)
 
# Only pop up an interactive window when running in an interactive/TTY context
if sys.stdout.isatty():
    plt.show()
 