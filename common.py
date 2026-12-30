"""Общие функции для защищённого клиента и сервера (учебный пример)."""
import hashlib
import os
import secrets

P = 2**127 - 1   # простое число, известно всем
G = 3            # основание, известно всем


def load_keys(filename):
    """Читает пару ключей из файла, а если файла нет, создаёт новую."""
    if os.path.exists(filename):
        with open(filename, encoding="utf-8") as f:
            private, public = map(int, f.read().split())
    else:
        private = secrets.randbelow(P - 2) + 1   # закрытый ключ
        public = pow(G, private, P)              # открытый ключ
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"{private}\n{public}\n")
    return private, public


def xor_stream(data, secret, nonce):
    """XOR данных с потоком байтов, полученным из общего секрета."""
    result = bytearray()
    for i in range(0, len(data), 32):            # блоками по 32 байта
        # для каждого блока свой кусок ключа: хеш секрета, nonce и номера
        block = hashlib.sha256(f"{secret}:{nonce}:{i}".encode()).digest()
        result += bytes(x ^ y for x, y in zip(data[i:i + 32], block))
    return bytes(result)


def encrypt(text, secret):
    """Шифрует строку, возвращает строку для отправки."""
    nonce = secrets.token_hex(8)   # случайное число, своё для каждого сообщения
    data = xor_stream(text.encode("utf-8"), secret, nonce)
    return f"{nonce} {data.hex()}\n"


def decrypt(line, secret):
    """Расшифровывает строку, полученную из сети."""
    nonce, data = line.split()
    return xor_stream(bytes.fromhex(data), secret, nonce).decode("utf-8")
