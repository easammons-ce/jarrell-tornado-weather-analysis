# Architecture

## Scope

The active project is deliberately small: [`src/jarrell_analysis.py`](../src/jarrell_analysis.py) is a single, procedural analysis script. There is no web service, database, local data lake, or background worker.

## Processing pipeline

```text
hard-coded station IDs and time window
                 |
                 v
three NOAA/NCEI Global Hourly CSV URLs
                 |
                 v
        pandas.read_csv (one DataFrame per station)
                 |
                 v
DATE parsing -> window filter -> timestamp sort/deduplication
                 |
                 v
ISD field parsers (TMP, DEW, SLP, WND) -> derived numeric columns
                 |
                 +--------------------------+
                 |                          |
                 v                          v
        terminal summaries      four Matplotlib panels
                                            |
                                            v
                                 jarrell_analysis.png
```

## Responsibilities in the script

### Configuration

The `stations` mapping supplies display labels and NCEI station IDs. Four timestamps define the observation window and the two event markers. They are constants rather than command-line or configuration-file inputs.

### Acquisition

For each station, the script constructs a 1997 Global Hourly URL and passes it directly to `pandas.read_csv`. Nothing is cached locally. A failed station download is reported and skipped, allowing the other stations to continue.

### Transformation

`DATE` is converted with `pandas.to_datetime`, rows are filtered to the configured interval, and duplicate timestamps are reduced to the first sorted record. Three small parser functions split comma-encoded ISD fields and scale integer values:

- `parse_temp` handles `TMP` and `DEW` and divides by 10.
- `parse_pressure` handles `SLP` and divides by 10.
- `parse_wind` takes the fourth element of `WND` and divides by 10.

Known missing-data sentinels return `None`; other parse exceptions also return `None`. No explicit quality-control flag filtering is performed.

### Presentation

The terminal summary reports temperature extrema and mean by station when valid observations exist. Matplotlib renders temperature, dew point, pressure, and wind speed on four vertically stacked axes. Each available station series is drawn independently, and two dashed vertical lines mark the configured tornado interval.

The output filename is fixed, so the PNG is written into the process's current working directory. The plot opens interactively only when standard output is attached to a terminal.

## Failure behavior

- A download or CSV-read error skips that station and continues.
- A missing `DATE` column or an empty filtered frame skips that station.
- Missing weather fields produce empty derived columns rather than stopping the run.
- If every station is skipped, the process exits with status 1.
- Filesystem errors while saving the figure are not caught.

## Verification boundary

The GitHub Actions workflow compiles the Python files and builds the distributable metadata. It intentionally avoids the live NOAA request so that the check does not confuse network availability with code correctness. No behavioral, numerical, or scientific-validation test suite exists in this repository.
