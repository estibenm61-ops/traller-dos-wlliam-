#!/usr/bin/env python3
import socket
import sys

SERVER_PATH = "/tmp/python_unix_socket_server_stream"

def run_unix_domain_socket_client():
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        print(f"Connecting to {SERVER_PATH}")
        sock.connect(SERVER_PATH)
    except socket.error as e:
        print(f"Connection error: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        message = "This is the message. This will be echoed back!"
        print(f"Sending: {message}")
        sock.sendall(message.encode())

        # Esperamos respuesta (echo)
        data = sock.recv(1024)
        print(f"Received echo: {data.decode()}")

        # Opcional: cerrar el servidor enviando DONE
        # sock.sendall("DONE".encode())
    finally:
        print("Closing client")
        sock.close()

if __name__ == '__main__':
    run_unix_domain_socket_client()#!/usr/bin/env python3
import socket
import sys

SERVER_PATH = "/tmp/python_unix_socket_server_stream"

def run_unix_domain_socket_client():
    sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        print(f"Connecting to {SERVER_PATH}")
        sock.connect(SERVER_PATH)
    except socket.error as e:
        print(f"Connection error: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        message = "This is the message. This will be echoed back!"
        print(f"Sending: {message}")
        sock.sendall(message.encode())

        # Esperamos respuesta (echo)
        data = sock.recv(1024)
        print(f"Received echo: {data.decode()}")

        # Opcional: cerrar el servidor enviando DONE
        # sock.sendall("DONE".encode())
    finally:
        print("Closing client")
        sock.close()

if __name__ == '__main__':
    run_unix_domain_socket_client()
