import io
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# ==========================================
# 1. GENERATE SAMPLE DATA (For Demonstration)
# ==========================================
# In practice, replace this block by loading your actual file:
# df = pd.read_csv('your_weather_data.csv')
sample_csv_data = """Date,Temperature_C,Humidity_Pct,WindSpeed_Kmh,Precipitation_Mm
2026-06-01,22.5,55,12,0.0
2026-06-02,24.1,50,15,0.0
2026-06-03,19.8,85,22,12.4
2026-06-04,18.0,90,18,8.2
2026-06-05,21.3,65,10,0.5
2026-06-06,25.4,45,8,0.0
2026-06-07,27.0,40,14,0.0
"""

# Load the data into a Pandas DataFrame
df = pd.read_csv(io.StringIO(sample_csv_data))

# ==========================================
# 2. DATA CLEANING & PREPARATION
# ==========================================
# Convert Date column to datetime objects for accurate chronological plotting
df["Date"] = pd.to_datetime(df["Date"])

# Handle potential missing values by interpolating numeric columns
df = df.interpolate(method="linear")

# Set the Date as the DataFrame index (helps with time-series operations)
df.set_index("Date", inplace=True)

# ==========================================
# 3. STATISTICAL ANALYSIS
# ==========================================
print("--- WEATHER DATA SUMMARY ---")
print(f"Date Range: {df.index.min().date()} to {df.index.max().date()}")
print(f"Max Temperature: {df['Temperature_C'].max()}°C")
print(f"Min Temperature: {df['Temperature_C'].min()}°C")
print(f"Average Humidity: {df['Humidity_Pct'].mean():.1f}%")
print(f"Total Rainfall: {df['Precipitation_Mm'].sum():.1f} mm\n")

# ==========================================
# 4. TREND VISUALIZATION
# ==========================================
# Use Seaborn styling for cleaner, modern aesthetics
sns.set_theme(style="whitegrid")

# Create a figure with two subplots stacked vertically
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

# Plot 1: Temperature Trend (Line Chart)
sns.lineplot(
    data=df,
    x=df.index,
    y="Temperature_C",
    marker="o",
    color="crimson",
    linewidth=2,
    ax=ax1,
)
ax1.set_title("Daily Temperature & Precipitation Trends", fontsize=14, pad=15)
ax1.set_ylabel("Temperature (°C)", fontsize=12)

# Plot 2: Precipitation Trend (Bar Chart)
ax2.bar(df.index, df["Precipitation_Mm"], color="dodgerblue", width=0.4)
ax2.set_ylabel("Precipitation (mm)", fontsize=12)
ax2.set_xlabel("Date", fontsize=12)

# Clean up date formatting on the X-axis
plt.xticks(rotation=45)
plt.tight_layout()

# Save and show the plot
plt.savefig("weather_report.png", dpi=300)
plt.show()
