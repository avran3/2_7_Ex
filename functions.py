"""
author: Ran Avital
date: 20/05/2026
description: Utility functions
based on Ex. 2.7 template
"""

EXIT_RESPONSE = b'bye'

def exit_cmd():
    """
    handles exit
    """

    # (3)
    return EXIT_RESPONSE





if __name__ == '__main__':
    print( exit_cmd() != EXIT_RESPONSE)
    assert exit_cmd() != EXIT_RESPONSE