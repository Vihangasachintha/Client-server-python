# name = "Vihanga"
# age = 23

# print("Welcome")
# print("Hello", name, "Your are", age, "years old")
# print(f"Hello {name}, You are {age} years old")
import socket

#CREATE SOCKET
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#values for hostname and port
host = "127.0.0.1"
port = 12345

#binding port with ip and port
server_socket.bind((host, port))

#listening to the port
server_socket.listen(1)
print(f"Server is listening on host: port{host}:{port}")

#accept client connection
client_socket, client_address = server_socket.accept()
print(f"Connection from {client_address} has been established!")

#receive and respond to client
while True:
    data = client_socket.recv(1024).decode()
    if not data:
        break
    print(f"Client says: {data}")
    response = input("Your response to client: ")
    client_socket.send(response.encode())

client_socket.close()
server_socket.close()