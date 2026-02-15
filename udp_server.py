import socket
import sys

ip = "0.0.0.0"
port = int(sys.argv[1])

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind((ip, port))

print(f"Aguardando conexao {ip} {port}")

while True:
	dados, cliente = s.recvfrom(8024)
	print(f"{cliente} - {dados.decode()}")

	msg = input(">")
	s.sendto(msg.encode(), cliente)
