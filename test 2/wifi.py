import socket
HOST = '192.168.1.8'
PORT = 4242  # Choose an available port
data = '{"accel", "gyro", "time": 1}'  # Your data to send
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
s.send(bytearray(data,'utf-8'))
s.settimeout(60)  # Set a timeout of 10 seconds (adjust as needed)
