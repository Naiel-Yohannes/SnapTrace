import shlex as sh
import subprocess
import json
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import socket

allowed_commands=["ps aux", "ss -tulpn", "who", "tail -n 50 /var/log/secure"]

def run_command(command):
  arg=sh.split(command)

  try:
    result=subprocess.run(arg, capture_output=True, text=True, timeout=10)
    if result.returncode == 0:
      return {
            "command": command,
            "status": "success",
            "output": result.stdout,
            "error": result.stderr,
            "returncode": result.returncode
          }
    else:
      return {
            "command": command,
            "status": "error",
            "output": result.stdout,
            "error": result.stderr,
            "returncode": result.returncode
          }

  except subprocess.TimeoutExpired:
    return {
      "command": command,
      "status": "timeout",
      "output": "",
      "error": f"Command '{command}' timed out after 10 seconds.",
      "returncode": None
    }

  except FileNotFoundError:
    return {
      "command": command,
      "status": "error",
      "output": "",
      "error": f"Command '{command}' not found.",
      "returncode": None
    }

def calculate_sha256(file_path):
  with open(file_path, "rb") as f:
    file_hash=hashlib.sha256(f.read()).hexdigest()
    return file_hash

def main():
  res=[]
  for i in allowed_commands:
    res.append(run_command(i))

  print(res)

  timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H-%M-%SZ")
  folder=Path("system_snapshots")
  folder.mkdir(parents=True, exist_ok=True)

  folderpath=folder / f"snapshots_{timestamp}"
  folderpath.mkdir(parents=True, exist_ok=True)
  filepath=folderpath / "snapshots.json"

  with open(filepath, "w") as f:
    json.dump(res, f, indent=2)

  manifest_filepath=folderpath / "manifest.json"

  manifest_data={
    "hostname": socket.gethostname(),
    "filename": filepath.name,
    "timestamp": timestamp,
    "size_bytes": filepath.stat().st_size,
    "sha256": calculate_sha256(filepath)
  }

  with open(manifest_filepath, 'w') as f:
    json.dump(manifest_data, f, indent=2)

if __name__ == "__main__":
    main()