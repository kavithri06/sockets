import socket

client = socket.socket()

client.connect(('localhost', 12345))

data = client.recv(1024).decode()

number = int(data)

square = number * number

print("received number:", number)

print("square is:", square)

client.close()