import os


def generate_report(summary):
    """
    Generate a text summary report.
    """

    os.makedirs("reports", exist_ok=True)

    report_path = "reports/summary_report.txt"

    with open(report_path, "w") as file:

        file.write("NYC TAXI EDA SUMMARY REPORT\n")
        file.write("=" * 40 + "\n\n")

        for key, value in summary.items():
            file.write(f"{key}: {value}\n")

    print(f"✓ Report saved to: {report_path}")