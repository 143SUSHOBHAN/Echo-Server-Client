import socket as sok

s = sok.socket(sok.AF_INET, sok.SOCK_STREAM)

port = 65432
lockal_Host = "127.0.0.1"
s.bind((lockal_Host,port))

s.listen()
print("Socket listennning")

conn, add = s.accept()
print(f"connected by {add}")

data = conn.recv(1024)
print(f"data received: {data.decode()}")

conn.sendall(data)

conn.close()
s.close()