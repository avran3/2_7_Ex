"""
author: Ran Avital
date: 20/05/2026
description: Protocol layer - wire format constants and send/receive primitives.
Both client and server import from here. Nothing application-specific lives here.
"""
import socket
import struct

LENGTH_FIELD_SIZE = 4
LEN_SIGN = 'I'   # 4-byte unsigned int for the length header
PORT = 20003

# Maps each valid command to its expected number of parameters
VALID_COMMANDS = {
    'DIR':             1,
    'DELETE':          1,
    'COPY':            2,
    'EXECUTE':         1,
    'TAKE_SCREENSHOT': 0,
    'SEND_PHOTO':      0,
    'EXIT':            0,
}


def check_cmd(data):
    """
    Return True if 'data' matches a known command with the correct parameter count.
    Example: 'DELETE c:\\work\\file.txt' -> True, 'DELETE' alone -> False
    """
    parts = data.split()
    if not parts:
        return False
    cmd = parts[0].upper()
    if cmd not in VALID_COMMANDS:
        return False
    return len(parts) - 1 == VALID_COMMANDS[cmd]


def create_msg(data):
    """Encode 'data' as a length-prefixed bytes packet ready to send."""
    encoded = data.encode()
    return struct.pack(LEN_SIGN, socket.htonl(len(encoded))) + encoded


def get_msg(my_socket):
    """
    Receive one length-prefixed message from the socket.
    Returns (True, message_str) on success, (False, error_str) on failure.
    """
    net_len = b''
    while len(net_len) < LENGTH_FIELD_SIZE:
        chunk = my_socket.recv(LENGTH_FIELD_SIZE - len(net_len))
        if not chunk:
            return False, "Connection closed while reading length"
        net_len += chunk

    msg_len = socket.ntohl(struct.unpack(LEN_SIGN, net_len)[0])

    msg = b''
    while len(msg) < msg_len:
        chunk = my_socket.recv(msg_len - len(msg))
        if not chunk:
            return False, "Connection closed while reading body"
        msg += chunk

    return True, msg.decode()


def send_msg(my_socket, data):
    """Send 'data' as a length-prefixed message over the socket."""
    packet = create_msg(data)
    sent = 0
    while sent < len(packet):
        sent += my_socket.send(packet[sent:])
