import csv
import random
from datetime import datetime, timedelta

def generate_sensor_data(filename="sensor_logs.csv", num_records=50):
    """Simulates thermal sensor readings from a manufacturing test bench."""
    headers = ["timestamp", "sensor_id", "temperature_c", "voltage_v", "status"]
    start_time = datetime.now() - timedelta(hours=num_records)

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)

        for i in range(num_records):
            timestamp = (start_time + timedelta(hours=i)).strftime("%Y-%m-%d %H:%M:%S")
            sensor_id = f"TH-SENSOR-{random.randint(1, 3):02d}"
            # Normal operating range: 65.0C - 85.0C, occasionally injects anomalies
            temp = round(random.uniform(62.0, 96.0), 2)
            voltage = round(random.uniform(4.8, 5.2), 2)
            status = "PASS" if 65.0 <= temp <= 88.0 else "FAIL"
            writer.writerow([timestamp, sensor_id, temp, voltage, status])

def analyze_sensor_logs(input_file="sensor_logs.csv", report_file="qa_summary_report.csv"):
    """Analyzes sensor logs, flags out-of-spec anomalies, and exports a QA summary."""
    total_readings = 0
    failed_readings = []
    temperatures = []

    with open(input_file, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total_readings += 1
            temp = float(row["temperature_c"])
            temperatures.append(temp)
            if row["status"] == "FAIL":
                failed_readings.append(row)

    avg_temp = round(sum(temperatures) / total_readings, 2)
    pass_rate = round(((total_readings - len(failed_readings)) / total_readings) * 100, 2)

    # Export failed anomalies for engineering review (Excel-ready CSV)
    with open(report_file, mode="w", newline="") as out_file:
        fieldnames = ["timestamp", "sensor_id", "temperature_c", "voltage_v", "status"]
        writer = csv.DictWriter(out_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(failed_readings)

    print(f"--- QA AUTOMATION SUMMARY ---")
    print(f"Total Readings Analyzed: {total_readings}")
    print(f"Average Temperature:     {avg_temp} °C")
    print(f"System Pass Rate:        {pass_rate}%")
    print(f"Anomalies Flagged:       {len(failed_readings)} (Exported to {report_file})")

if __name__ == "__main__":
    generate_sensor_data()
    analyze_sensor_logs()