"""
Scan sample data loaders.
"""

# Standard Library
from pathlib import Path

TEST_DATA_DIR = Path(__file__).parent / "test-data"


def load_chatscan_txt() -> str:
    """
    Load the contents of the chatscan.txt test data file.

    :return:
    """

    return (TEST_DATA_DIR / "chatscan.txt").read_text()


def load_chatscan_faulty_txt() -> str:
    """
    Load the contents of the chatscan-faulty.txt test data file.

    :return:
    """

    return (TEST_DATA_DIR / "chatscan-faulty.txt").read_text()


def load_dscan_txt() -> str:
    """
    Load the contents of the dscan.txt test data file.

    :return:
    """

    return (TEST_DATA_DIR / "dscan.txt").read_text()


def load_fleetcomp_txt() -> str:
    """
    Load the contents of the fleetcomp.txt test data file.

    :return:
    """

    return (TEST_DATA_DIR / "fleetcomp.txt").read_text()
