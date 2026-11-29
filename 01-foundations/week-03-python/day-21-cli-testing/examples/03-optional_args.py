"""
Optional Arguments
"""

"""
Positional Argument

"""

import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--hostname")  #

args = parser.parse_args()

print(args.hostname)