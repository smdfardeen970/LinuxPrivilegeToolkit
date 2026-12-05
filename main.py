import os
import io
from datetime import datetime
from contextlib import redirect_stdout

from scanner.system_scan import scan_system
from scanner.permission_scan import scan_permissions
from scanner.suid_scan import scan_suid
from scanner.sudo_scan import scan_sudo

def main():
    print("\n====================================")
    print(" LINUX PRIVILEGE ESCALATION TOOLKIT")
    print("====================================")

    output = io.StringIO()

    with redirect_stdout(output):
        scan_system()
        scan_permissions()
        scan_suid()
        scan_sudo()

    results = output.getvalue()
    print(results)

    os.makedirs("reports", exist_ok=True)

    filename = "reports/security_report.txt"

    with open(filename, "w") as report:
        report.write("LINUX SECURITY SCAN REPORT\n")
        report.write("Date: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")
        report.write("=" * 45 + "\n")
        report.write(results)

    print("\nSecurity report generated successfully!")
    print("Saved as:", filename)
    print("\nALL SECURITY SCANS COMPLETED")

if __name__ == "__main__":
    main()
