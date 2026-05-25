"""
author: Ran Avital
date: 20/05/2026
description: a client utility that supports the following server operations:
DIR, DELETE, COPY, EXECUTE, TAKE_SCREENSHOT, SEND_PHOTO, EXIT
NAME            - Present directory list of the server path provided as a parameter
DELETE          - Deletes the file in the server path provided as a parameter
COPY            - copies a file in the server path provided as two parameters - source and destination
EXECUTE         - Executes the file on the server path provided as a parameter
TAKE_SCREENSHOT - Takes a screenshot  server computer
SEND_PHOTO      - Receives a copy of screenshot image
EXIT            - Disconnect from the server and presents 'bye'.
"""

import socket
import struct
import logging
import client_functions as cf
import protocol as pr

SERVER_IP = '127.0.0.1'
SERVER_PORT = 20003
MESSAGE = ''
HEADER_LEN = 2
LEN_SIGN = 'H'
LENGTH_FIELD_SIZE = 4

def my_send(my_socket, packet):
    # 1. Get the length
    length = len(packet)
    # 2. Convert Host to Network Short (Teacher's style)
    network_length = socket.htons(length)
    # 3. Pack it into 2 bytes
    # header = struct.pack(LEN_SIGN, network_length)
    # 4. Send header then message
    # packet_len = socket.htons(len(MESSAGE))
    #sent = 0
    #while sent < LENGTH_FIELD_SIZE:
    #    sent += my_socket.send(struct.pack(LEN_SIGN, network_length)[sent:])
    # send the message
    sent = 0
    print(length)
    while sent < length:
        sent += my_socket.send(packet[sent:])
        #sent += my_socket.send(packet[sent:].encode())
    # send the message

def main():
    # print instructions
    print('Welcome to remote computer application. Available commands are:\n')
    print('TAKE_SCREENSHOT\nSEND_PHOTO\nDIR\nDELETE\nCOPY\nEXECUTE\nEXIT')

    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    my_socket.connect((SERVER_IP, SERVER_PORT))

    #cmd = input("Please enter command: \n")
    #cmd = 'EXIT'
    #continue_flag = cf.send_request(my_socket, cmd)

    try:
        while True:
            cmd = input("Please enter command:\n")
            #cmd = 'EXIT'
            print(cmd)
            if pr.check_cmd(cmd):
                packet = pr.create_msg(cmd)
                print(packet)
                #my_socket.send(packet)
                my_send(my_socket,packet)
                cf.handle_server_response(my_socket, cmd)
                if cmd == 'EXIT':
                    break
            else:
                print("Not a valid command, or missing parameters\n")

        # my_socket.connect((SERVER_IP, SERVER_PORT))
        # # 1. Get the length
        # length = len(MESSAGE)
        # # 2. Convert Host to Network Short (Teacher's style)
        # network_length = socket.htons(length)
        # # 3. Pack it into 2 bytes
        # # header = struct.pack(LEN_SIGN, network_length)
        # # 4. Send header then message
        # # packet_len = socket.htons(len(MESSAGE))
        # sent = 0
        # while sent < LENGTH_FIELD_SIZE:
        #     sent += my_socket.send(struct.pack(LEN_SIGN, network_length)[sent:])
        # # send the message
        # sent = 0
        # while sent < len(MESSAGE):
        #     sent += my_socket.send(MESSAGE[sent:].encode())
        # # send the message
        #
        # # receive the message length
        # net_len = b''
        # while len(net_len) < LENGTH_FIELD_SIZE:
        #     net_packet = my_socket.recv(LENGTH_FIELD_SIZE - len(net_len))
        #     if not net_packet:
        #         break
        #     net_len += net_packet
        # if len(net_len) == LENGTH_FIELD_SIZE:
        #     packet_len = socket.ntohs(struct.unpack(LEN_SIGN, net_len)[0])
        #     # receive the actual message
        #     packet = ''
        #     while len(packet) < packet_len:
        #         buf = my_socket.recv(packet_len - len(packet)).decode()
        #         if buf == '':
        #             break
        #         packet += buf
        #     print(packet)
    except socket.error as msg:
        print('error in communication with server - ' + str(msg))
    finally:
        my_socket.close()


if __name__ == '__main__':
    # Setting level to INFO tells Python to capture INFO, WARNING, ERROR, and CRITICAL
    logging.basicConfig(
        filename='client_activity.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    main()
