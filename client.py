import socket

# Send a message to the UDP server and wait for a response
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
    client_socket.settimeout(3.0) #
    client_socket.sendto(b"Hello, UDP Server!", ("127.0.0.1", 5005))
    data, server_addr = client_socket.recvfrom(1024)
    

print("Server:", data.decode())
print("Server address:", server_addr)