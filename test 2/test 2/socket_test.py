import socket

s = socket.socket()

s.bind(('192.168.1.8', 225))
s.listen(0)

while True:
    client, addr = s.accept()
    
    with open("left_wheel.txt", "r", encoding="utf-8") as file:  # Open file in text mode with specified encoding
        data = file.read().encode("utf-8")  # Read the file and encode it to bytes
        client.sendall(data)
    
    print("Data sent")
    client.close()
