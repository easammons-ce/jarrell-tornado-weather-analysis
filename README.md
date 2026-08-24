# Jarrell Tornado Surface-Weather Analysis

[![Smoke checks](https://github.com/easammons-ce/jarrell-tornado-weather-analysis/actions/workflows/smoke-checks.yml/badge.svg)](https://github.com/easammons-ce/jarrell-tornado-weather-analysis/actions/workflows/smoke-checks.yml)

An exploratory Python analysis of NOAA/NCEI surface observations surrounding the May 27, 1997 Jarrell, Texas tornado. The script downloads Global Hourly records for three station IDs, extracts four reported weather variables, prints temperature summaries, and builds a four-panel time-series figure.

This repository is a focused portfolio artifact: it presents the working tornado-weather analysis separately from two unrelated early plotting experiments, which remain available under [`archive/`](archive/README.md) for provenance.

## Result

![Four time-series panels for temperature, dew point, pressure, and wind speed](docs/images/jarrell_analysis.png)

The checked-in figure was regenerated from the unchanged script on August 24, 2026. In that run, KGRK and KACT supplied values that could be plotted; KAUS downloaded successfully but had no valid temperature observations in the configured window and does not appear in the figure.

## What the script does

- Builds NOAA/NCEI Global Hourly CSV URLs for the station labels and IDs declared in the script: `KGRK` (`72257603902`), `KAUS` (`72254513904`), and `KACT` (`72256013959`).
- Filters records to May 27, 1997 from 09:00 through 21:00 using the `DATE` field.
- Keeps the first record at duplicate timestamps.
- Decodes temperature (`TMP`), dew point (`DEW`), sea-level pressure (`SLP`), and wind speed (`WND`), including the format's missing-value sentinels handled by the script.
- Prints minimum, maximum, and mean temperature when a station has valid values.
- Saves a 300-DPI PNG with vertical markers at the configured tornado start and end times.

The project demonstrates remote-data ingestion, defensive parsing of encoded observation fields, time-series filtering, descriptive statistics, and multi-panel visualization with pandas and Matplotlib. It is an exploratory visualization—not a meteorological reconstruction or evidence that the plotted surface conditions caused the tornado.

## Run it

Requirements: Python 3.9 or newer, internet access, and access to `www.ncei.noaa.gov`.

```powershell
git clone https://github.com/easammons-ce/jarrell-tornado-weather-analysis.git
cd jarrell-tornado-weather-analysis
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install .
python src\jarrell_analysis.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` and run `python src/jarrell_analysis.py`.

The script has no command-line options. It prints its summaries to the terminal and writes `jarrell_analysis.png` in the current working directory. To regenerate the checked-in portfolio image instead:

```powershell
Push-Location docs\images
python ..\..\src\jarrell_analysis.py
Pop-Location
```

## Repository guide

```text
src/jarrell_analysis.py              active analysis (original source, renamed)
docs/images/jarrell_analysis.png     generated example result
docs/architecture.md                 processing pipeline and failure behavior
docs/data-notes.md                   source, field, timezone, and interpretation notes
archive/                             unrelated historical experiments and output
.github/workflows/smoke-checks.yml   syntax and package-build checks
pyproject.toml                       project metadata and runtime dependencies
```

## Important limitations

- The script parses NOAA `DATE` values and the two event-marker timestamps without assigning time zones or performing a conversion. The figure must not be interpreted as proving that the observation times and local tornado times are aligned.
- A nearby station is only a point observation; it does not represent conditions along the tornado path.
- When a timestamp has multiple ISD reports, the script keeps the first one without selecting by report type or quality-control flag.
- The input is downloaded at runtime and is not versioned here, so future upstream revisions or availability can affect reproducibility.
- There are no automated behavioral or scientific-validity tests. Continuous integration only checks Python syntax and whether the project can be packaged.

See [Data notes](docs/data-notes.md) for the full interpretation cautions and [Architecture](docs/architecture.md) for the implementation walkthrough.

## Sources

- [NOAA National Centers for Environmental Information: Global Hourly](https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database)
- [Integrated Surface Data format documentation](https://www.ncei.noaa.gov/pub/data/noaa/isd-format-document.pdf)
- [National Weather Service Austin/San Antonio: May 27, 1997 Central Texas tornadoes](https://www.weather.gov/ewx/may271997)

## License

Code and documentation are available under the [MIT License](LICENSE). NOAA/NCEI observations remain subject to their source terms and attribution guidance.
