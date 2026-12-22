import sys
import unittest


class CaesarCipher:
    def __init__(self, shift):
        self.shift = shift

    def transform(self, text, shift):
        result = []
        for char in text:
            if 'a' <= char <= 'z':
                result.append(chr((ord(char) - ord('a') + shift) % 26 + ord('a')))
            elif 'A' <= char <= 'Z':
                result.append(chr((ord(char) - ord('A') + shift) % 26 + ord('A')))
            else:
                result.append(char)
        return ''.join(result)

    def encrypt(self, text):
        return self.transform(text, self.shift)

    def decrypt(self, text):
        return self.transform(text, -self.shift)


def save_result(result, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(result)


def main():
    if sys.argv[1].lower() == "test":
        unittest.main(argv=[sys.argv[0]])
        return
    if len(sys.argv) < 3:
        print("Использование:")
        print('  python wwww.py encrypt 3 "Hello, world!"')
        print('  python wwww.py decrypt 3 "Khoor, zruog!"')
        print("  python wwww.py test")
        sys.exit(1)

    mode = sys.argv[1].lower()

    try:
        shift = int(sys.argv[2])
    except ValueError:
        print("Сдвиг должен быть числом.")
        sys.exit(1)

    if len(sys.argv) >= 4:
        text = " ".join(sys.argv[3:])
    else:
        print("Введите текст:")
        text = input()

    cipher = CaesarCipher(shift)

    if mode == "encrypt":
        result = cipher.encrypt(text)
        filename = "encrypted.txt"
    elif mode == "decrypt":
        result = cipher.decrypt(text)
        filename = "decrypted.txt"
    else:
        print("Неизвестный режим. Используйте encrypt или decrypt.")
        sys.exit(1)

    print("Результат:", result)
    save_result(result, filename)
    print(f"Сохранено в файл: {filename}")


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt(self):
        cipher = CaesarCipher(3)
        self.assertEqual(cipher.encrypt("Hello, world!"), "Khoor, zruog!")

    def test_decrypt(self):
        cipher = CaesarCipher(3)
        self.assertEqual(cipher.decrypt("Khoor, zruog!"), "Hello, world!")

    def test_roundtrip(self):
        cipher = CaesarCipher(5)
        text = "Hello, world!"
        self.assertEqual(cipher.decrypt(cipher.encrypt(text)), text)


if __name__ == "__main__":
    main()