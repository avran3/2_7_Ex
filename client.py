"""
author: Ran Avital
date: 20/05/2026
description: Client entry point.
Reads user commands, validates them via protocol, delegates send/receive
to client_functions. No raw socket I/O here.
Supported commands: DIR, DELETE, COPY, EXECUTE, TAKE_SCREENSHOT, SEND_PHOTO, EXIT
"""
import socket
import logging
import client_functions as cf
import protocol as pr

SERVER_IP = '127.0.0.1'
SERVER_PORT = pr.PORT


def main():
    print('Welcome to remote computer application. Available commands are:\n')
    print('TAKE_SCREENSHOT\nSEND_PHOTO\nDIR\nDELETE\nCOPY\nEXECUTE\nEXIT')

    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    my_socket.connect((SERVER_IP, SERVER_PORT))

    try:
        while True:
            cmd = input("Please enter command:\n")
            if pr.check_cmd(cmd):
                cf.send_request(my_socket, cmd)
                cf.handle_server_response(my_socket, cmd)
                if cmd.upper() == 'EXIT':
                    break
            else:
                print("Not a valid command, or missing parameters\n")
    except socket.error as msg:
        print('error in communication with server - ' + str(msg))
    finally:
        my_socket.close()


if __name__ == '__main__':
    logging.basicConfig(
        filename='client_activity.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    main()
