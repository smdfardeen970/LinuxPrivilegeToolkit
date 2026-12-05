
import platform
import getpass
import os

def scan_system():
    print("\n===== SYSTEM INFORMATION =====")

    print("Operating System:", platform.system())
    print("Hostname:", platform.node())
    print("Kernel Version:", platform.release())
    print("Current User:", getpass.getuser())
    print("Python Version:", platform.python_version())
    print("Process ID:", os.getpid())

    print("==============================")

if __name__ == "__main__":
    scan_system()
