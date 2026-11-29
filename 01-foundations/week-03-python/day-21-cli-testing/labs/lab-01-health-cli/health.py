"""
Lab 1 - Build a healthcheck CLI tool

"""

import argparse

def check_cpu(cpu):

    if cpu >= 90:
        return "CRITICAL"

    if cpu >= 80:
        return "WARNING"

    return "OK"



def main():


    parser = argparse.ArgumentParser(
        description="Server health Checker"
    )

    parser.add_argument(
        "--hostname",
        required=True
    )

    parser.add_argument(
        "--cpu",
        type=int,
        required=True
    )


    args = parser.parse_args()

    status = check_cpu(args.cpu)


    print(f"Server: {args.hostname}")
    print(f"CPU: {args.cpu}")
    print(f"Status: {status}")

if __name__ == "__main__":
    main()

