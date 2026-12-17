
def troubleshoot(issue):
    issue = issue.lower()

    if "wifi" in issue or "internet" in issue:
        category = "Network Connectivity Issue"
        solution = [
            "Check whether Wi-Fi is enabled.",
            "Restart your router.",
            "Reconnect to your Wi-Fi network.",
            "Run the Windows Network Troubleshooter.",
            "Check your IP address using ipconfig."
        ]

    elif "slow" in issue:
        category = "System Performance Issue"
        solution = [
            "Open Task Manager.",
            "Check CPU and memory usage.",
            "Close unnecessary applications.",
            "Disable unnecessary startup programs.",
            "Restart your computer."
        ]

    elif "printer" in issue:
        category = "Printer Issue"
        solution = [
            "Check the printer connection.",
            "Verify the default printer.",
            "Check the print queue.",
            "Restart the Print Spooler service.",
            "Check for printer driver updates."
        ]

    else:
        category = "Unknown Issue"
        solution = [
            "Gather more details about the problem.",
            "Check for error messages.",
            "Restart the affected application.",
            "Contact IT support if the issue persists."
        ]

    return category, solution
