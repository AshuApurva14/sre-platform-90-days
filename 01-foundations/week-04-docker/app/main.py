"""
build.py
"""

import argparse

from health import check_resource
from logging_config import configure_logging


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="SRE server health toolkit"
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

    parser.add_argument(
        "--memory",
        type=int,
        required=True

    )

    parser.add_argument(
        "--disk",
        type=int,
        required=True
    )

    parser.add_argument(
        "--verbose",
        action="store_true"
    )

    return parser.parse_args()



def main():

    args = parse_arguments()

    configure_logging(args.verbose)


    try:

        cpu_status = check_resource(
            args.cpu,
            "CPU"
        )

        memory_status = check_resource(
            args.memory,
            "Memory"
        )


        disk_status = check_resource(
            args.disk,
            "Disk"
        )

        print(
            f"Server: {args.hostname}"
        )

        print(
           f"CPU: {args.cpu}%"
           f"[{cpu_status}]"
        )

       
        print(
           f"Memory: {args.memory}%"
           f"[{memory_status}]"
        )

        print(
            f"Disk: {args.disk}"
            f"[{disk_status}]"
        )

    except ValueError  as error:

        print(
            f"ERROR: {error}"
        )

if __name__ == "__main__":
    main()