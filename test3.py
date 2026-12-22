import unittest
from wwwwwww import CaesarCipher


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
    unittest.main()