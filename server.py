import socket
import threading

HOST = "127.0.0.1"  # Localhost
PORT = 9090

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []

# A lock ensures only one thread updates our lists at a time
list_lock = threading.Lock()


def broadcast(message):
    """Sends a byte message to all connected clients."""
    with list_lock:
        for client in clients:
            try:
                client.send(message)
            except Exception:
                # If sending fails, we handle cleanup inside the client's own thread
                pass


def handle(client):
    """Handles continuous communication with a specific client."""
    while True:
        try:
            # Receive message from client
            message = client.recv(1024)
            if not message:
                # If client disconnects gracefully, recv returns empty bytes
                raise ConnectionResetError

            # Safely find the nickname for server-side logging
            with list_lock:
                if client in clients:
                    idx = clients.index(client)
                    current_nickname = nicknames[idx]
                else:
                    break

            print(f"{current_nickname} says: {message.decode('utf-8').strip()}")

            # Relay the message to everyone else
            broadcast(message)

        except Exception:
            # Cleanup disconnected client safely
            with list_lock:
                if client in clients:
                    index = clients.index(client)
                    nickname = nicknames[index]

                    # Remove from lists FIRST using the correct indices
                    clients.remove(client)
                    nicknames.remove(nickname)

                    client.close()

                    print(f"{nickname} disconnected.")
                    # Broadcast exit message to remaining users
                    broadcast(
                        f"Server: {nickname} left the chat!\n".encode("utf-8")
                    )
            break


def receive():
    """Accepts new incoming connections and performs the initial handshake."""
    while True:
        client, address = server.accept()
        print(f"Connected with {str(address)}.")

        try:
            # Handshake protocol
            client.send("NICK".encode("utf-8"))
            nickname = client.recv(1024).decode("utf-8").strip()

            if not nickname:
                client.close()
                continue

            with list_lock:
                nicknames.append(nickname)
                clients.append(client)

            print(f"Nickname of the client is {nickname}")
            broadcast(
                f"Server: {nickname} connected to the server!\n".encode(
                    "utf-8"
                )
            )
            client.send("Connected to the server!\n".encode("utf-8"))

            # Spin up a dedicated thread for this client
            thread = threading.Thread(target=handle, args=(client,))
            thread.daemon = (
                True  # Allows server to close cleanly even if threads are running
            )
            thread.start()

        except Exception as e:
            print(f"Error handling initial connection: {e}")
            client.close()


print("Server is online and listening...")
receive()