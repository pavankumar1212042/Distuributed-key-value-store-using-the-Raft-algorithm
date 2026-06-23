import socket

def start_server(host, port):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)
    print(f"Server listening on {host}:{port}")
    
    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Connection accepted from {client_address}")
        
        data = client_socket.recv(1024)
        print(f"Received: {data.decode()}")
        
        client_socket.close()

if __name__ == "__main__":
    HOST = "localhost"
    PORT = 5000
    start_server(HOST, PORT)