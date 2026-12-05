
import os
import stat

def scan_permissions():
    print("\n===== PERMISSION SECURITY SCAN =====")

    paths = ["/etc/passwd", "/etc/shadow", "/tmp"]

    for path in paths:
        try:
            info = os.stat(path)
            permissions = stat.filemode(info.st_mode)

            print(f"\nPath: {path}")
            print(f"Permissions: {permissions}")

            if path == "/etc/shadow" and info.st_mode & 0o004:
                print("WARNING: Shadow file is world-readable!")
            elif path == "/etc/passwd" and info.st_mode & 0o002:
                print("WARNING: Passwd file is world-writable!")
            else:
                print("No basic permission warning detected.")

        except PermissionError:
            print(f"Access denied: {path}")
        except FileNotFoundError:
            print(f"File not found: {path}")

    print("\n===== SCAN COMPLETED =====")


if __name__ == "__main__":
    scan_permissions()
