"""
Logging configuration for the health check tool.
"""

import logging

def configure_logging(verbose=False):

    level = (
        logging.DEBUG
        if verbose
        else logging.INFO
    )

    logging.basicConfig(
        level=level,
        format=(
            "%(asctime)s | "
            "%(levelname)s | "
            "%(name)s | "
            "%(message)s"
            
        )
    )