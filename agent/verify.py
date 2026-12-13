from pathlib import Path
import json
import sys
from collector import calculate_sha256

def main():
  try:
    if len(sys.argv) < 2:
      print("Pass the manifest file path as an argument")
      sys.exit(1)

    file_path=Path(sys.argv[1])

    with open(file_path, 'r') as f:
      data=json.load(f) 

    original_file=file_path.parent / data["filename"]

    verify_hash=calculate_sha256(original_file)

    if data["sha256"]==verify_hash:
      print("file is verified")
      sys.exit(0)
    else:
      print("file is not verified")
      sys.exit(1) 

  except FileNotFoundError as e:
    print(f"Error: File not found: {e.filename}")
    sys.exit(1)

if __name__ == "__main__":
  main()