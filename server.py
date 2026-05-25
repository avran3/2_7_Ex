"""
author: Ran Avital
date: 20/05/2026
description: Server entry point.
Accepts clients one at a time. For each client, receives commands via
protocol.get_msg, dispatches to server_functions, replies via protocol.send_msg.
No business logic here - that lives in server_functions.py.
"""
import socket
import logging
import protocol as pr
import server_functions as sf


IP = '0.0.0.0'
PORT = pr.PORT
QUEUE_SIZE = 1


def handle_client(comm_socket):
    """Serve a single connected client until EXIT or disconnect."""
    while True:
        valid, data = pr.get_msg(comm_socket)
        if not valid:
            logging.warning(f"Receive error: {data}")
            break

        logging.info(f"Command received: {data}")

        valid, command, params = sf.check_client_request(data)
        if not valid:
            pr.send_msg(comm_socket, 'Error: invalid command')
            continue

        response = sf.handle_client_request(command, params)
        pr.send_msg(comm_socket, response)

        if command == 'EXIT':
            break


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind((IP, PORT))
        server_socket.listen(QUEUE_SIZE)
        logging.info("SERVER STATUS: Online and operating normally.")
        print('server is up!!!')

        while True:
            comm_socket, client_address = server_socket.accept()
            logging.info(f"New connection from {client_address}")
            try:
                handle_client(comm_socket)
            except socket.error as msg:
                print('client socket disconnected - ' + str(msg))
            finally:
                comm_socket.close()
                logging.info("Connection closed.")
    except socket.error as msg:
        print('failed to open server socket - ' + str(msg))
    finally:
        server_socket.close()


if __name__ == '__main__':
    logging.basicConfig(
        filename='server_activity.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    main()
