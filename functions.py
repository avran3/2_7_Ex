"""
author: Ran Avital
date: 20/05/2026
description: Shared utility functions used by server_functions.
"""

import os
import shutil
import subprocess
import glob
import pyautogui

EXIT_RESPONSE = 'bye'
FILE_PATH = 'screen.jpg'

def exit_cmd():
    """Return the standard EXIT response string."""
    return EXIT_RESPONSE


def dir_cmd(path):
    """Return the list of files in the directory response string."""
    try:
        entries = glob.glob(path)
        #entries = os.listdir(path)
        return '\n'.join(entries) if entries else 'Empty directory'
    except OSError as e:
        return f'Error: {e}'


def delete_cmd(path):
    """Return the Deleted successfully or error response string."""

    try:
        os.remove(path)
        return 'Deleted successfully'
    except OSError as e:
        return f'Error: {e}'

def copy_cmd(src, dst):
    """Return the Copied successfully or error response string."""

    try:
        shutil.copy2(src, dst)
        return 'Copied successfully'
    except OSError as e:
        return f'Error: {e}'

def execute_cmd(path):
    """Return the Executed successfully or error response string."""
    if not os.path.isfile(path):
        return f'Error: The file does not exist. ({path})'
    else:
        try:
            subprocess.call(path)
            #os.startfile(path)
            return 'Executed successfully'
        except OSError as e:
            return f'Error: {e}'

def take_screenshot_cmd():
    # (7) photo bytes are saved separately after this string response
    image = pyautogui.screenshot()
    image.save(FILE_PATH)
    return 'Screenshot taken'

def send_photo_cmd():
    # (7) photo bytes are sent separately after this string response
    with open(FILE_PATH, "rb") as file:
        image_bytes = file.read()
    return image_bytes.decode('latin-1')

if __name__ == '__main__':
    assert exit_cmd() == EXIT_RESPONSE
    print("functions.py self-test passed")
