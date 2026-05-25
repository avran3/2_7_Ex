"""
author: Ran Avital
date: 20/05/2026
description: Client-side functions.
Handles sending requests and processing server responses.
All socket I/O goes through protocol.py - no raw recv/send here.
"""
import protocol as pr


def send_request(my_socket, cmd):
    """Build and send a protocol message for the given command."""
    pr.send_msg(my_socket, cmd)


def handle_server_response(my_socket, cmd):
    """
    Receive the server's response and present it to the user.
    SEND_PHOTO requires an extra receive for the binary image data.
    """
    if cmd.upper() == 'SEND_PHOTO':
        _receive_photo(my_socket)
        return

    valid, response = pr.get_msg(my_socket)
    if valid:
        print(f"Server: {response}")
    else:
        print(f"Error receiving response: {response}")


def _receive_photo(my_socket):
    """Receive and save the screenshot image sent by the server."""
    # (10) receive the length header, then the raw binary photo bytes
    pass
