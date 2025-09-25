# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python data analysis project focused on analyzing SMS event patterns from JSON data. The main script (`sms_peaks.py`) fetches event data from a GitHub Gist and identifies peak SMS sending periods.

## Key Components

### sms_peaks.py
The main analysis script that:
- Fetches JSON event data from: https://gist.githubusercontent.com/jkemp101/e445403f89fb24b9e4e431754e5cd513/raw/
- Filters events to isolate SMS send events (`event_name == 'sent_sms'`)
- Groups events by minute
- Identifies "peaks" (minutes with >30 SMS sends)
- Outputs results in chronological order

## Commands

### Running the Analysis
```bash
python3 sms_peaks.py
```

## Dependencies

The script requires the following Python packages:
- `requests` - for fetching data from the Gist
- Standard library: `json`, `datetime`, `collections`

## Development Notes

- The script uses a threshold of 30 SMS sends per minute to define a "peak"
- Event timestamps are expected in ISO format (e.g., "2025-01-01T12:59:14")
- The script extracts JSON from the Gist HTML response by finding the array boundaries