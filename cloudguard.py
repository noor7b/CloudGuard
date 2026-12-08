import subprocess
import sys

print("===== Welcome to CloudGuard =====", flush=True)

print("\n[1] Running security scan...", flush=True)
subprocess.run([sys.executable, "scanner.py"], check=True)

print("\n[2] Analyzing security results...", flush=True)
subprocess.run([sys.executable, "analyzer.py"], check=True)

print("\n===== CloudGuard Completed =====")