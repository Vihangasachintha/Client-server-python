import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 12345

client_socket.connect((host, port))
print(f"Connected to server at {host}:{port}")

while True:
    message = input("Enter message to send to server (or 'exit' to quit): ")
    if message.lower() == 'exit':
        break
    client_socket.send(message.encode())
    response = client_socket.recv(1024).decode()
    print(f"Server says: {response}")   
    
client_socket.close()
server_socket.close()