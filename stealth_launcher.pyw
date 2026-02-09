import subprocess
import os

if __name__ == "__main__":
    # Launch main.py with pythonw (no console window)
    script_path = os.path.abspath("main.py")
    subprocess.Popen(["pythonw", script_path, "--start"], creationflags=subprocess.CREATE_NO_WINDOW)
