# Data and interpretation notes

## Upstream source

The script reads comma-separated files from NOAA's National Centers for Environmental Information (NCEI) Global Hourly archive, part of the Integrated Surface Database. URLs are assembled at runtime from the year `1997` and the station IDs declared in the script.

No raw source file is committed to this repository. This keeps the project small, but it also means a run depends on the upstream service and on whatever version of each file NCEI serves at that time.

## Fields used

| Source field | Derived column | Script behavior |
| --- | --- | --- |
| `DATE` | index-like time axis | Parsed with `pandas.to_datetime`, filtered, sorted, and deduplicated |
| `TMP` | `Temperature_C` | First comma-delimited value divided by 10; `9999` becomes missing |
| `DEW` | `Dewpoint_C` | Same parser and scaling as temperature |
| `SLP` | `Pressure_hPa` | First value divided by 10; `99999` becomes missing |
| `WND` | `WindSpeed_mps` | Fourth comma-delimited value divided by 10; `9999` becomes missing |

The compound ISD fields contain additional metadata, including quality indicators. The current parser does not use those indicators and should not be treated as a complete implementation of the ISD format.

## Time handling

The largest interpretation risk is timezone handling. The script creates naive pandas timestamps for both the CSV `DATE` field and the event window. It does not attach timezone metadata, verify the source convention, or convert the documented local tornado time into the same reference frame as the observations.

Consequently, the dashed event markers are the values encoded by the program, but their alignment with the observations has not been validated. Any scientific follow-up should explicitly localize both sources and document daylight-saving handling before comparing them.

## Selection and missing data

- The window is inclusive from `1997-05-27 09:00` through `1997-05-27 21:00` as interpreted by the script.
- Multiple reports can share a timestamp. After sorting, the script retains the first record; it does not prefer METAR, synoptic, or higher-quality reports.
- A station may be omitted from one or more panels when values are missing or cannot be parsed.
- The plot connects remaining observations with straight segments. A line does not imply that unobserved values between reports are known.

## Spatial and scientific scope

These are point measurements from three station records, not observations along the tornado track. Distance, elevation, instrument exposure, reporting schedule, and local boundaries can all make one station differ from conditions in Jarrell. The visualization is useful for exploratory comparison, but it is not a causal analysis, forecast evaluation, damage survey, or authoritative event reconstruction.

For a stronger analysis, validate station metadata and timezones, retain source snapshots and checksums, apply documented quality flags, justify report selection, and compare the results with radar and official event records.

## Reference documentation

- [NCEI Integrated Surface Database overview](https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database)
- [ISD format document](https://www.ncei.noaa.gov/pub/data/noaa/isd-format-document.pdf)
- [NWS Austin/San Antonio event page](https://www.weather.gov/ewx/may271997)
