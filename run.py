import os
import sys
import subprocess

# Get current folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Change to project directory
os.chdir(BASE_DIR)

# Run Streamlit
subprocess.run([
    sys.executable,
    "-m",
    "streamlit",
    "run",
    "app.py"
])