import socket


def start_server():
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Get the local machine name
    host = "127.0.0.1"  # localhost
    PORT = 12345

    # Bind the socket to a specific address and port
    server_socket.bind((host, PORT))

    # Listen for incoming connections
    server_socket.listen()
    print(f"Server listening on {host}:{PORT}")

    # Wait for a client connection
    client_socket, address = server_socket.accept()
    print(f"Connection from {address}")

    # Receive a message from the client
    message = client_socket.recv(1024).decode("utf-8")
    print(f"Received from client: {message}")

    # Send a response to the client
    response = "Hello, Client!"
    client_socket.send(response.encode("utf-8"))

    # Close the connections
    client_socket.close()
    server_socket.close()


# Start the server
start_server()
