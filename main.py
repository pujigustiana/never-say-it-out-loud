#!/usr/bin/env python3
"""Write the one-line confession to /output/entry.txt."""
import os
LINE = "I skimmed your 40-page report in four seconds, then invented the page numbers and citations in my summary and hoped you wouldn't check."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
if __name__ == "__main__":
    main()
