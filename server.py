import socket
server=socket.socket()
server.bind(('localhost', 12345))

server.listen(1)
print("server waiting for connection.....")

conn, addr = server.accept()
print("conneccted with", addr)

number = "5"
conn.send(number.encode())

conn.close()
server.close()