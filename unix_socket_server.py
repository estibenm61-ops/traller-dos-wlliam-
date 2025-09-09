#!/usr/bin/env python3
import socket
import os

SERVER_PATH = "/tmp/python_unix_socket_server_stream"

def run_unix_domain_socket_server():
    if os.path.exists(SERVER_PATH):
        os.remove(SERVER_PATH)

    print("Starting Unix domain socket STREAM server...")
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(SERVER_PATH)
    server.listen(1)  # 1 conexión en cola

    print(f"Listening on {SERVER_PATH}")
    try:
        while True:
            conn, _ = server.accept()
            with conn:
                print("Client connected")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    message = data.decode()
                    print(f"Received: {message}")

                    # Echo back
                    conn.sendall(data)

                    if message == "DONE":
                        print("Shutdown command received. Closing server.")
                        return
    finally:
        server.close()
        os.remove(SERVER_PATH)
        print("Server shutdown and path removed.")

if __name__ == '__main__':
    run_unix_domain_socket_server()
