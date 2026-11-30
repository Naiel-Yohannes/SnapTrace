import shlex as sh
import subprocess
import json
from datetime import datetime
from pathlib import Path

allowed_commands=["ps aux", "ss -tulpn", "who", "sudo tail -n 50 /var/log/secure"]

def run_command(command):
  arg=sh.split(command)

  try: 
    result=subprocess.run(arg, capture_output=True, text=True, timeout=10)
    if result.returncode == 0:
      return {
            "processes": command,
            "status": "success",
            "output": result.stdout,
            "error": result.stderr,
            "returncode": result.returncode
          }
    else:
      return {
            "processes": command,
            "status": "error",
            "output": result.stdout,
            "error": result.stderr,
            "returncode": result.returncode
          }
  
  except subprocess.TimeoutExpired:
    return {
      "processes": command,
      "status": "timeout",
      "output": "",
      "error": f"Command '{command}' timed out after 10 seconds.",
      "returncode": "none"
    }

  except FileNotFoundError:
    return {
      "processes": command,
      "status": "error",
      "output": "",
      "error": f"Command '{command}' not found.",
      "returncode": "none"
    } 

res=[]
for i in allowed_commands:
  res.append(run_command(i))

print(res)

timestamp=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
folder=Path("system_snapshots")
folder.mkdir(parents=True, exist_ok=True)

filepath=folder / f"snapshots_{timestamp}.json"

with open(filepath, "w") as f:
  json.dump(res, f, indent=2)