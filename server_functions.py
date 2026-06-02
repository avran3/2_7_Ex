"""
author: Ran Avital
date: 20/05/2026
description: Server-side business logic.
Parses and validates client commands, executes them, and returns responses.
No socket I/O here - that is handled by server.py via protocol.py.
"""
import protocol as pr
import functions as fn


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
    if not pr.check_cmd(data):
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
        return fn.exit_cmd()

    elif command == 'DIR':
        path = params[0]
        return fn.dir_cmd(path)

    elif command == 'DELETE':
        path = params[0]
        return fn.delete_cmd(path)

    elif command == 'COPY':
        src, dst = params[0], params[1]
        return fn.copy_cmd(src, dst)

    elif command == 'EXECUTE':
        path = params[0]
        return fn.execute_cmd(path)

    elif command == 'TAKE_SCREENSHOT':
        return fn.take_screenshot_cmd()

    elif command == 'SEND_PHOTO':
        return fn.send_photo_cmd()

    return 'Unknown command'
