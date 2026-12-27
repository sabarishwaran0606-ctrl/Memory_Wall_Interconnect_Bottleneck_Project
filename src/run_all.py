from pathlib import Path
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
subprocess.check_call([sys.executable,str(ROOT/"src"/"simulate.py")])
subprocess.check_call([sys.executable,str(ROOT/"src"/"plots.py")])
print("Simulation completed. See results/.")
