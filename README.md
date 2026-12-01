# Should a family take a bank loan for solar panels and a battery?

A Python project that tests whether a bank loan for solar panels and a
battery pays for itself, and which system size is best.

## What it does
- Analyzes 30 days of hourly solar output and household demand
- Finds the peak production time (around 12:00)
- Simulates a battery (charge, discharge, grid buy and sell) hour by hour
- Calculates the loan payment and the monthly saving
- Finds the best number of panels and battery size (grid search)

## Result
- Example system (8 panels + 5 kWh battery): saves about $14.88 per month
- Best system found: 6 panels + 5 kWh battery, saving about $16.54 per month

## Files
- solar_data_30days.csv: hourly data for 30 days
- daily_summary_30days.csv: daily totals
- calculation.py: battery, loan and saving calculation
- graph.py: graphs used in the presentation

## Note
The data is simulated (based on the sun's daily path, random cloud cover
and a typical usage pattern). Prices and interest rate are assumptions.

## How to run
1. Keep all files in the same folder
2. Run: python calculation.py
