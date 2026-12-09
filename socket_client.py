import socket


def start_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Get the local machine name
    host = "127.0.0.1"  # localhost
    PORT = 12345

    # Connect to the server
    client_socket.connect((host, PORT))

    # Send a message to the server
    message = "Hello, Server!"
    client_socket.send(message.encode("utf-8"))

    # Receive a response from the server
    response = client_socket.recv(1024).decode("utf-8")
    print(f"Received from server: {response}")

    # Close the connection
    client_socket.close()


# Start the client
start_client()
