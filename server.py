import socket

# Create a UDP server socket, bind to localhost/port, and echo back messages
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
    server_socket.bind(("0.0.0.0", 5005))
    while True:
        byte_data, client_addr = server_socket.recvfrom(1024)
        data = byte_data.decode().upper()
        print("Received:", data)
        if data == "W":
            print("accelrating")
        elif data == "S":
            print("Break!!")
        elif data == "A":
            print("Turn left")
        elif data == "D":
            print("Turn right")
        else:
            print("wrong button!")
