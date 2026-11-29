"""
Choices with arguments
"""

"""
Choices with arguments

"""

import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--environment", 
                    choices=[
                        "dev",
                        "test",
                        "prod"
                    ]

)  

args = parser.parse_args()

print(args)