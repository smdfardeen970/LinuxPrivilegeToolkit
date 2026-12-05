
import subprocess

def scan_sudo():
    print("\n===== SUDO SECURITY SCAN =====")

    try:
        result = subprocess.run(
            ["sudo", "-n", "-l"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            print("Sudo permissions:")
            print(result.stdout)

            if "NOPASSWD" in result.stdout:
                print("[WARNING] Passwordless sudo permission found.")
            else:
                print("[INFO] No passwordless sudo entry detected.")

        else:
            print("Sudo permissions could not be checked.")
            print(result.stderr.strip())

    except subprocess.TimeoutExpired:
        print("Sudo scan timed out.")

    except FileNotFoundError:
        print("Sudo command not found.")

    print("\n===== SUDO SCAN COMPLETED =====")


if __name__ == "__main__":
    scan_sudo()
