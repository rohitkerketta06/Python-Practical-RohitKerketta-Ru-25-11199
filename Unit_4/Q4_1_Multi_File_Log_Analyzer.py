
# Name: Rohit Kerketta
# ERP No.: RU-25-11199
# Unit: 4
# Question Number: 4.1
# Program: Multi-File Log Analyzer and Report Generator

import os

script_folder = os.path.dirname(os.path.abspath(__file__))
folder_name = os.path.join(script_folder, "sample_logs")

error_count = 0
warning_count = 0
info_count = 0

all_errors = []

if not os.path.exists(folder_name):
    os.makedirs(folder_name)
    print("Sample logs folder created.")

log_files = [
    file_name for file_name in os.listdir(folder_name)
    if file_name.endswith(".txt")
]

if not log_files:
    print("No log files found in sample_logs folder.")

else:
    for file_name in log_files:
        file_path = os.path.join(folder_name, file_name)

        with open(file_path, "r") as log_file:
            for line_number, line in enumerate(log_file, start=1):

                if "ERROR" in line.upper():
                    error_count += 1
                    all_errors.append(
                        (file_name, line_number, line.strip())
                    )

                elif "WARNING" in line.upper():
                    warning_count += 1

                elif "INFO" in line.upper():
                    info_count += 1

    report = f"""
LOG ANALYSIS REPORT
===================

Total Log Files: {len(log_files)}

Total Errors: {error_count}
Total Warnings: {warning_count}
Total Info Messages: {info_count}

ERROR DETAILS:
"""

    if all_errors:
        for error in all_errors:
            report += (
                f"\nFile: {error[0]}"
                f"\nLine Number: {error[1]}"
                f"\nMessage: {error[2]}\n"
            )
    else:
        report += "\nNo errors found."

    report_path = os.path.join(script_folder, "log_report.txt")

    with open(report_path, "w") as report_file:
        report_file.write(report)

    print(report)
    print("Report saved successfully inside Unit_4.")
