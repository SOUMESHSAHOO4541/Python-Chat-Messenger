import socket
import threading

HOST = '127.0.0.1'
PORT = 1234 # You can use any port between 0 to 65535
LISTENER_LIMIT = 5
active_clients = [] # List of all currently connected users

# Function to listen for upcoming messages from a client
def listen_for_messages(client, username):

    while 1:

        message = client.recv(2048).decode('utf-8')
        if message != '':

            final_msg = username + '~' + message
            send_messages_to_all(final_msg)

        else:
            print(f"The message send from client {username} is empty")


# Function to send message to a single client
def send_message_to_client(client, message):

    client.sendall(message.encode())

# Function to send any new message to all the clients that
# are currently connected to this server
def send_messages_to_all(message):

    for user in active_clients:

        send_message_to_client(user[1], message)

# Function to handle client
def client_handler(client):

    # Server will listen for client message that will
    # Contain the username
    while 1:

        username = client.recv(2048).decode('utf-8')
        if username != '':
            active_clients.append((username, client))
            prompt_message = "SERVER~" + f"{username} added to the chat"
            send_messages_to_all(prompt_message)
            break
        else:
            print("Client username is empty")

    threading.Thread(target=listen_for_messages, args=(client, username, )).start()

# Main function
def main():

    # Creating the socket class object
    # AF_INET: we are going to use IPv4 addresses
    # SOCK_STREAM: we are using TCP packets for communication
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Creating a try catch block
    try:
        # Provide the server with an address in the form of
        # host IP and port
        server.bind((HOST, PORT))
        print(f"Running the server on {HOST} {PORT}")
    except:
        print(f"Unable to bind to host {HOST} and port {PORT}")

    # Set server limit
    server.listen(LISTENER_LIMIT)

    # This while loop will keep listening to client connections
    while 1:

        client, address = server.accept()
        print(f"Successfully connected to client {address[0]} {address[1]}")

        threading.Thread(target=client_handler, args=(client, )).start()


if __name__ == '__main__':
    main()

"""import socket
import threading

HOST = '127.0.0.1'
PORT = 1234
LISTENER_LIMIT = 5

active_clients = []  # List of all (username, socket) connected

# Function to listen for messages from one client
def listen_for_messages(client, username):
    while True:
        try:
            message = client.recv(2048).decode('utf-8')
            if message:
                final_msg = f"{username}~{message}"
                send_messages_to_all(final_msg)
            else:
                remove_client(username, client)
                break
        except:
            remove_client(username, client)
            break

# Send message to a specific client
def send_message_to_client(client, message):
    try:
        client.sendall(message.encode())
    except:
        client.close()

# Broadcast to all clients
def send_messages_to_all(message):
    for user in active_clients:
        send_message_to_client(user[1], message)

# Remove a disconnected client
def remove_client(username, client):
    try:
        active_clients.remove((username, client))
        print(f"[DISCONNECT] {username} removed.")
        send_messages_to_all(f"SERVER~{username} left the chat.")
        client.close()
    except ValueError:
        pass

# Handle each client after connection
def client_handler(client):
    while True:
        try:
            username = client.recv(2048).decode('utf-8')
            if username:
                active_clients.append((username, client))
                print(f"[NEW USER] {username} joined.")
                send_messages_to_all(f"SERVER~{username} joined the chat.")
                break
            else:
                continue
        except:
            return

    # Start thread to listen to this client
    threading.Thread(target=listen_for_messages, args=(client, username), daemon=True).start()

# Main server loop
def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server.bind((HOST, PORT))
        server.listen(LISTENER_LIMIT)
        print(f"[SERVER STARTED] Listening on {HOST}:{PORT}...")
    except Exception as e:
        print(f"[ERROR] Could not bind to {HOST}:{PORT} - {e}")
        return

    while True:
        client, address = server.accept()
        print(f"[CONNECTION] {address[0]}:{address[1]} connected.")
        threading.Thread(target=client_handler, args=(client,), daemon=True).start()

if __name__ == '__main__':
    main()"""
