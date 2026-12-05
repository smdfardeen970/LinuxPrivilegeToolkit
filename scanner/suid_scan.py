
import os
import stat

def scan_suid():
    print("\n===== SUID SECURITY SCAN =====")

    for root, dirs, files in os.walk("/usr/bin"):
        for filename in files:
            path = os.path.join(root, filename)

            try:
                info = os.stat(path)

                if info.st_mode & stat.S_ISUID:
                    print("[SUID FOUND]", path)

            except (PermissionError, FileNotFoundError):
                continue

    print("\n===== SUID SCAN COMPLETED =====")


if __name__ == "__main__":
    scan_suid()
