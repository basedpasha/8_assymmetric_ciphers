import secrets
import socket

p = 2**127 - 1   # большое простое число (открытое)
g = 3            # основание (открытое)

a = secrets.randbelow(p - 2) + 1     # секрет клиента, не передаётся
A = pow(g, a, p)                     # A = g^a mod p

with socket.socket() as sock:
    sock.connect(("localhost", 9092))
    with sock.makefile("r", encoding="utf-8") as reader:
        sock.sendall(f"{p} {g} {A}\n".encode())   # отправляем p, g, A
        print(f"Отправлено: p={p}, g={g}, A={A}")

        B = int(reader.readline())                # получаем B
        print(f"Получено: B={B}")

        K = pow(B, a, p)                          # K = B^a mod p
        print(f"Общий секрет K = {K}")
