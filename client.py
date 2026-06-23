import socket

def send_message(host, port, message):
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((host, port))
        client_socket.sendall(message.encode())
        print(f"Sent: {message}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    HOST = "localhost"
    PORT = 5000
    msg = "Hello, Raft Server!"
    send_message(HOST, PORT, msg)