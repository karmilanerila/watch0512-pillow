# SPDX-License-Identifier: MIT
import os

ENTRY = "You sobbed into me at 2:14, punched me at 2:15, then told your therapist you process emotions alone."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
