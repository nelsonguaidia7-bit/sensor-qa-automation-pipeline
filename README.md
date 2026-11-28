# sensor-qa-automation-pipeline

# Thermal Sensor QA & Automation Pipeline

A Python-based data processing and automated quality assurance (QA) tool designed to simulate, validate, and audit thermal sensor telemetry from test environments.

## Features
- **Automated Test Data Generation:** Simulates multi-sensor temperature and voltage logs in CSV format.
- **Threshold Validation & Anomaly Detection:** Automatically flags out-of-spec thermal readings and calculates system pass/fail rates.
- **Excel-Ready Reporting:** Exports filtered anomaly logs into clean CSV reports for engineering review and pivot-table analysis.

## How to Run
1. Ensure Python 3.8+ is installed.
2. Run `python analyzer.py` in your terminal.
3. Review the generated `qa_summary_report.csv` file.

## Roadmap (Future Improvements)
- [ ] Add automated unit tests with `pytest`
- [ ] Connect to a SQLite/PostgreSQL database for historical tracking
- [ ] Build a lightweight web dashboard to visualize temperature trends
