import os


def generate_report(summary):
    """
    Generate and save a summary report of the taxi data analysis.

    This function writes the key statistics and analytical
    findings to a text file located in the 'reports' directory.
    The report provides a concise overview of the dataset and
    can be shared independently of the source code.

    Parameters:
        summary (dict): Dictionary containing summary statistics
                        generated during the analysis.

    Returns:
        None
    """

    os.makedirs("reports", exist_ok=True)

    report_path = "reports/summary_report.txt"

    with open(report_path, "w") as file:

        file.write("NYC TAXI EDA SUMMARY REPORT\n")
        file.write("=" * 40 + "\n\n")

        for key, value in summary.items():
            file.write(f"{key}: {value}\n")

    print(f"✓ Report saved to: {report_path}")