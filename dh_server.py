import secrets   # надёжные случайные числа
import socket    # работа с сетью

with socket.socket() as sock:                  # TCP-сокет
    sock.bind(("", 9092))
    sock.listen(1)
    print("Сервер Диффи-Хеллмана ждёт клиента")
    conn, addr = sock.accept()
    # makefile позволяет читать из сокета построчно
    with conn, conn.makefile("r", encoding="utf-8") as reader:
        p, g, A = map(int, reader.readline().split())   # получаем p, g, A
        print(f"Получено: p={p}, g={g}, A={A}")

        b = secrets.randbelow(p - 2) + 1       # секрет сервера, не передаётся
        B = pow(g, b, p)                       # B = g^b mod p
        conn.sendall(f"{B}\n".encode())
        print(f"Отправлено: B={B}")

        K = pow(A, b, p)                       # общий секрет K = A^b mod p
        print(f"Общий секрет K = {K}")
