"""
Log Tool CLI

"""

import argparse

parser = argparse.ArgumentParser(
    description="Inspect a Log File"
)

parser.add_argument("filename", help="path to the log file")

args = parser.parse_args()

print(f"Log file selected: {args.filename}")



