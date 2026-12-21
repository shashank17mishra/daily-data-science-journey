# Day 110: Pandas Datetime Operations (.dt)

## Overview
Implement feature extraction, temporal filtering, elapsed time calculation, and resampling operations using Pandas datetime accessor (.dt).

## Objectives
- Master data manipulation using Pandas Datetime Operations (.dt).
- Verify data transformation outputs.

## Key Concepts
Pandas provides the `.dt` accessor for Series containing datetime objects, allowing element-wise temporal feature extraction such as `.dt.year`, `.dt.month`, `.dt.day_name()`, and `.dt.quarter`. When calculating durations, subtract datetime Series to obtain Timedelta objects, then use `.dt.total_seconds()` to convert differences cleanly into arbitrary time units (seconds, minutes, hours, days). Time series resampling is handled using `.resample()` after setting a datetime index.
