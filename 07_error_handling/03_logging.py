"""
Topic: Logging
--------------
What is it?   A better print() for real programs: messages with levels and timestamps.
Why need it?  You can turn messages on/off by level and save them to a file.
Real world:   Production AI services log every request, warning and error.

Levels (lowest -> highest):  DEBUG, INFO, WARNING, ERROR, CRITICAL

Run me:  python 03_logging.py
"""

import logging

# Set up logging once at the start of your program
logging.basicConfig(
    level=logging.INFO,     # show INFO and above (DEBUG is hidden)
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logging.debug("Hidden: level is INFO, so DEBUG is not shown")
logging.info("Program started")
logging.warning("Disk space is getting low")
logging.error("Could not load the model file")


def load_data(path):
    logging.info(f"Loading data from {path}")
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        logging.exception("Failed to load data")   # also logs the error details
        return None


load_data("missing_dataset.csv")
logging.info("Program finished")
