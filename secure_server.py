import socket
from common import P, load_keys, encrypt, decrypt

private, public = load_keys("server_keys.txt")   # ключи сервера

with socket.socket() as sock:
    sock.bind(("", 9093))
    sock.listen(1)
    print("Защищённый сервер ждёт клиента")
    conn, addr = sock.accept()
    with conn, conn.makefile("r", encoding="utf-8") as reader:
        client_public = int(reader.readline())    # 1. открытый ключ клиента
        conn.sendall(f"{public}\n".encode())      # 2. отправляем свой открытый
        # общий секрет: чужой открытый ключ в степени своего закрытого
        secret = pow(client_public, private, P)

        for line in reader:                       # пока клиент присылает строки
            print("Зашифровано:", line.strip())
            text = decrypt(line, secret)
            print("Расшифровано:", text)
            conn.sendall(encrypt(f"Получено: {text}", secret).encode())
    print("Клиент отключился")
