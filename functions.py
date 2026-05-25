"""
author: Ran Avital
date: 20/05/2026
description: Shared utility functions used by server_functions.
"""

EXIT_RESPONSE = 'bye'


def exit_cmd():
    """Return the standard EXIT response string."""
    return EXIT_RESPONSE


if __name__ == '__main__':
    assert exit_cmd() == EXIT_RESPONSE
    print("functions.py self-test passed")
