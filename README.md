# Sprint-4
Contains the work for a two week sprint of making a database of weather conditions around a tornado

# Jarrell Tornado Project

This project pulls hourly surface weather observations from NOAA's Integrated
Surface Database (ISD) for three Central Texas stations and plots temperature,
dew point, pressure, and wind speed around the time of the May 27, 1997
Jarrell, Texas tornado. The goal is to visualize how surface conditions
shifted before and after the tornado touched down.

## Instructions for Build and Use

Steps to build and/or run the software:

1. Clone this repository and navigate into the project folder.
2. Install Python 3.9+ and the required libraries.
3. Ensure you have an active internet connection, since the script downloads data directly from NOAA at runtime.

Instructions for using the software:

1. Run python jarrell_analysis.py from the project directory.
2. Review the printed summary statistics (max/min/avg temperature) for each station in the terminal.
3. Open jarrell_analysis.png, generated in the same directory, to view the four-panel plot of temperature, dew point, pressure, and wind speed with the tornado window marked in red/orange.

## Development Environment

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3.9+
* pandas
* matplotlib

## Useful Websites to Learn More

I found these websites useful in developing this software:

* [NOAA.gov](https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database)
* [ISDformat.gov](https://www.ncei.noaa.gov/pub/data/noaa/isd-format-document.pdf)
* [Weather.gov](https://www.weather.gov/ewx/may271997)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Cache downloaded NOAA CSVs locally to avoid re-fetching on every run
* [ ] Add error-tolerant retry logic for flaky NOAA server responses
* [ ] Overlay radar-derived tornado track data alongside the surface observations
