import socket
from common import P, load_keys, encrypt, decrypt

private, public = load_keys("client_keys.txt")   # ключи клиента

with socket.socket() as sock:
    sock.connect(("localhost", 9093))
    with sock.makefile("r", encoding="utf-8") as reader:
        sock.sendall(f"{public}\n".encode())      # отправляем открытый ключ
        server_public = int(reader.readline())    # получаем ключ сервера
        secret = pow(server_public, private, P)   # тот же секрет, что у сервера
        print("Защищённое соединение установлено")

        while True:
            text = input("Сообщение (exit для выхода): ")
            if text == "exit":
                break
            sock.sendall(encrypt(text, secret).encode())
            line = reader.readline()
            if not line:                          # сервер отключился
                break
            print("Ответ сервера:", decrypt(line, secret))
