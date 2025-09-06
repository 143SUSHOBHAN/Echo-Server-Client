import socket as csock

csock = csock.socket(csock.AF_INET, csock.SOCK_STREAM)
data = input("Enter data: ")

#connection
host = "127.0.0.1"
port = 65432
csock.connect((host,port))

#data send
csock.sendall(data.encode())

recdata = csock.recv(1012)

print(f"Sended data by server {recdata.decode()}")
csock.close()