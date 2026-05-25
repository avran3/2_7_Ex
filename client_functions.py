"""
author: Ran Avital
date: 20/05/2026
description: Client functions
"""

import socket
import struct
import protocol as pr

def handle_server_response(my_socket, cmd):
    """
    Receive the response from the server and handle it, according to the request
    For example, DIR should result in printing the contents to the screen,
    Note- special attention should be given to SEND_PHOTO as it requires and extra receive
    """
    # (8) treat all responses except SEND_PHOTO
    print ('we reached this far')

    # now we care what the client sent us
    # 1. Receive the message length header (4 bytes)
    net_len = b''
    while len(net_len) < pr.LENGTH_FIELD_SIZE :
        packet = my_socket.recv(pr.LENGTH_FIELD_SIZE - len(net_len))
        if not packet:
            break
        net_len += packet
        print(f'net_lenn: {net_len}')
    if len(net_len) == pr.LENGTH_FIELD_SIZE:
        # 2. Unpack and convert Network to Host long
        # This matches the client's packet_len = socket.ntohs(...)
        server_msg_len = socket.ntohl(struct.unpack(pr.LEN_SIGN, net_len)[0])
        print(f'server_msg_len: {server_msg_len}')

        # 3. Receive the actual message based on that length
        server_msg = b''
        while len(server_msg) < server_msg_len:
            buf = my_socket.recv(server_msg_len - len(server_msg))
            if not buf:
                break
            server_msg += buf

        print(f"Received from client: {server_msg.decode()}")
    # (10) treat SEND_PHOTO




def send_request(my_socket,cmd):
    continue_flag = True
    """
    if protocol_solution.check_cmd(cmd):
        packet = protocol_solution.create_msg(cmd)
        my_socket.send(packet)
        handle_server_response(my_socket, cmd)
        """
    if cmd == 'EXIT':
        continue_flag = False
        """

            else
        print("Not a valid command, or missing parameters\n")
        """
    return continue_flag


