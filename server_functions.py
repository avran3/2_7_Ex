"""
author: Ran Avital
date: 20/05/2026
description: Server-side business logic.
Parses and validates client commands, executes them, and returns responses.
No socket I/O here - that is handled by server.py via protocol.py.
"""
import os
import protocol
import functions


def check_client_request(data):
    """
    Parse the raw command string from the client.
    Uses protocol.check_cmd for syntax validation, then checks that
    parameters actually make sense (e.g. source file exists for COPY).

    Returns:
        valid   (bool)   - True if command and params are acceptable
        command (str)    - The command name, e.g. "DIR"
        params  (list)   - List of parameter strings
    """
    if not protocol.check_cmd(data):
        return False, "", []

    parts = data.split()
    command = parts[0].upper()
    params = parts[1:]

    # (6) add per-command param validation here, e.g.:
    # if command == 'DELETE' and not os.path.isfile(params[0]):
    #     return False, command, params

    return True, command, params


def handle_client_request(command, params):
    """
    Execute the validated command and return the response string.

    Returns:
        response (str) - the text to send back to the client
    """
    if command == 'EXIT':
        return functions.exit_cmd()

    elif command == 'DIR':
        path = params[0]
        try:
            entries = os.listdir(path)
            return '\n'.join(entries) if entries else 'Empty directory'
        except OSError as e:
            return f'Error: {e}'

    elif command == 'DELETE':
        path = params[0]
        try:
            os.remove(path)
            return 'Deleted successfully'
        except OSError as e:
            return f'Error: {e}'

    elif command == 'COPY':
        src, dst = params[0], params[1]
        try:
            import shutil
            shutil.copy2(src, dst)
            return 'Copied successfully'
        except OSError as e:
            return f'Error: {e}'

    elif command == 'EXECUTE':
        path = params[0]
        try:
            os.startfile(path)
            return 'Executed successfully'
        except OSError as e:
            return f'Error: {e}'

    elif command == 'TAKE_SCREENSHOT':
        # (7) take screenshot, save to file, return confirmation
        return 'Screenshot taken'

    elif command == 'SEND_PHOTO':
        # (7) photo bytes are sent separately after this string response
        return 'SEND_PHOTO'

    return 'Unknown command'
