""""
author: Ran Avital
date: 20/05/2026
description: a server utility that supports the following client requests:
DIR, DELETE, COPY, EXECUTE, TAKE_SCREENSHOT, SEND_PHOTO, EXIT
NAME            - Sends directory list of the server path provided as a parameter
DELETE          - Deletes the file in the server path provided as a parameter
COPY            - Copies a file in the server path provided as two parameters - source and destination
EXECUTE         - Executes the file on the server path provided as a parameter
TAKE_SCREENSHOT - Takes a screenshot  server computer
SEND_PHOTO      - Sends a copy of screenshot image
EXIT            - Disconnects from the client  and sends 'bye'.
after a client is disconnected, the server is ready to accept a new client
"""

import socket
import struct
import logging
import protocol as pr
import server_functions


IP = '0.0.0.0'
PORT = 20003
QUEUE_SIZE = 1
MAX_PACKET = 2
SHORT_SIZE = 2

ANSWER = 'have a nice day'


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind((IP, PORT))
        # 1. Log a regular uptime note (INFO level)
        logging.info("SERVER STATUS: Online and operating normally.")
        server_socket.listen(QUEUE_SIZE)
        print('server is up!!!')
        # endless loop to receive client after client
        while True:
            comm_socket, client_address = server_socket.accept()
            try:
                # now we care what the client sent us
                # 1. Receive the message length header (4 bytes)
                net_len = b''

                while len(net_len) < pr.LENGTH_FIELD_SIZE:
                    packet = comm_socket.recv(pr.LENGTH_FIELD_SIZE - len(net_len))
                    if not packet:
                        break
                    net_len += packet
                    print(f'net_len: {net_len}')
                if len(net_len) == pr.LENGTH_FIELD_SIZE:
                    # 2. Unpack and convert Network to Host Short
                    # This matches the client's packet_len = socket.ntohs(...)
                    client_msg_len = socket.ntohl(struct.unpack(pr.LEN_SIGN, net_len)[0])
                    print(f'client_msg_len: {client_msg_len}')

                    # 3. Receive the actual message based on that length
                    client_msg = b''
                    while len(client_msg) < client_msg_len:
                        buf = comm_socket.recv(client_msg_len - len(client_msg))
                        if not buf:
                            break
                        client_msg += buf

                    print(f"Received from client: {client_msg.decode()}")
                # send the length of the message
                packet_len = socket.htonl(len(ANSWER))
                sent = 0
                while sent < pr.LENGTH_FIELD_SIZE:
                    sent += comm_socket.send(struct.pack(pr.LEN_SIGN, packet_len)[sent:])
                # send the message
                sent = 0
                while sent < len(ANSWER):
                    sent += comm_socket.send(ANSWER[sent:].encode())
            except socket.error as msg:
                print('client socket disconnected- ' + str(msg))
            finally:
                comm_socket.close()
                # 1. Log a regular uptime note (INFO level)
                logging.info("SERVER STATUS: Closing  normally.")
    except socket.error as msg:
        print('failed to open server socket - ' + str(msg))
    finally:
        server_socket.close()


if __name__ == '__main__':
    # Setting level to INFO tells Python to capture INFO, WARNING, ERROR, and CRITICAL
    logging.basicConfig(
        filename='server_activity.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    main()
