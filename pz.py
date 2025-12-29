
class CaesarCipher:  
    def __init__(self, shift=3):
        self.shift = shift
    
    def encrypt(self, text: str) -> str:
        result = []
        for char in text:
            if char.isalpha():  
                base = ord('A') if char.isupper() else ord('a')
                if 'А' <= char <= 'я':
                    base = ord('А') if char.isupper() else ord('а')
                new_pos = (ord(char) - base + self.shift) % 32
                result.append(chr(base + new_pos))
            else:
                result.append(char)
        
        return ''.join(result)
    def decrypt(self, text: str) -> str:
        temp_cipher = CaesarCipher(-self.shift)
        return temp_cipher.encrypt(text)
class AtbashCipher:
    def __init__(self):
        self.mapping = self._create_mapping()
    
    def _create_mapping(self):
        mapping = {}
        eng = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for i in range(26):
            mapping[eng[i]] = eng[25 - i]  # A → Z
            mapping[eng[i].lower()] = eng[25 - i].lower()  # a → z
        rus = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
        for i in range(32):
            mapping[rus[i]] = rus[31 - i]  # А → Я
            mapping[rus[i].lower()] = rus[31 - i].lower()  # а → я
        return mapping
    def encrypt(self, text: str) -> str:
        result = []
        for char in text:
            result.append(self.mapping.get(char, char))
        return ''.join(result)
    
    def decrypt(self, text: str) -> str:
        return self.encrypt(text)
class CipherDescriptor: 
    def __init__(self, cipher_type='caesar', shift=3):
        self.cipher_type = cipher_type
        self.shift = shift
        self.storage_name = None
    def __set_name__(self, owner, name):
        self.storage_name = '_' + name
    def __get__(self, obj, objtype=None):
        encrypted = getattr(obj, self.storage_name, '')
        if self.cipher_type == 'caesar':
            cipher = CaesarCipher(self.shift)
            return cipher.decrypt(encrypted)
        else: 
            cipher = AtbashCipher()
            return cipher.decrypt(encrypted)
    
    def __set__(self, obj, value):
        if not isinstance(value, str):
            raise TypeError("Можно записывать только строки!")
        # Создаем нужный шифр и шифруем
        if self.cipher_type == 'caesar':
            cipher = CaesarCipher(self.shift)
            encrypted = cipher.encrypt(value)
        else:  # atbash
            cipher = AtbashCipher()
            encrypted = cipher.encrypt(value)
        
        # Сохраняем ЗАШИФРОВАННЫЙ текст в скрытое поле
        setattr(obj, self.storage_name, encrypted)
class SecretMessage:
    caesar_field = CipherDescriptor(cipher_type='caesar', shift=5)
    atbash_field = CipherDescriptor(cipher_type='atbash')
    def __init__(self, caesar_text, atbash_text):
        # При создании объекта данные автоматически шифруются
        self.caesar_field = caesar_text
        self.atbash_field = atbash_text
    def show_secrets(self):
        #Показывает как хранятся данные на самом деле
        print(f"Спрятано (Цезарь): {self._caesar_field}")
        print(f"Спрятано (Атбаш): {self._atbash_field}")
class MyEncryptor:
    def __init__(self):
        self.caesar = CaesarCipher(shift=7)
        self.atbash = AtbashCipher()
    
    def encrypt_all(self, text):
        print(f"Оригинал: {text}")
        print(f"Цезарь (7): {self.caesar.encrypt(text)}")
        print(f"Атбаш: {self.atbash.encrypt(text)}")
    
    def decrypt_caesar(self, text):
        return self.caesar.decrypt(text)
print("1. Шифр Цезаря:")
caesar_cipher = CaesarCipher(shift=3)
text = "Привет Мир!"
print(f"   Оригинал: {text}")
encrypted = caesar_cipher.encrypt(text)
print(f"   Зашифровано: {encrypted}")
decrypted = caesar_cipher.decrypt(encrypted)
print(f"   Расшифровано: {decrypted}")

print("\n2. Шифр Атбаш:")
atbash_cipher = AtbashCipher()
print(f"   Оригинал: {text}")
encrypted = atbash_cipher.encrypt(text)
print(f"   Зашифровано: {encrypted}")
decrypted = atbash_cipher.decrypt(encrypted)
print(f"   Расшифровано: {decrypted}")

print("\n3. Разные сдвиги Цезаря:")
caesar_shift1 = CaesarCipher(shift=1)
caesar_shift5 = CaesarCipher(shift=5)
text = "ABC"
print(f"   Текст: {text}")
print(f"   Сдвиг 1: {caesar_shift1.encrypt(text)}")
print(f"   Сдвиг 5: {caesar_shift5.encrypt(text)}")

print("\n1. Создаем секретное сообщение:")
secret = SecretMessage("Мой пароль: 123", "Секретная информация")
print(f"   Читаем поле Цезаря: {secret.caesar_field}")
print(f"   Читаем поле Атбаш: {secret.atbash_field}")

print("\n2. Как это реально хранится:")
secret.show_secrets()

print("\n3. Меняем значения:")
secret.caesar_field = "Новый пароль: 456"
secret.atbash_field = "Еще один секрет"
print(f"   Новый Цезарь: {secret.caesar_field}")
print(f"   Новый Атбаш: {secret.atbash_field}")

print("\n4. Проверяем хранение:")
secret.show_secrets()

print("\nМой шифратор в работе:")
my_encryptor = MyEncryptor()
my_encryptor.encrypt_all("Секретное сообщение")

encrypted_text = my_encryptor.caesar.encrypt("Проверка")
print(f"\nЗашифровано: {encrypted_text}")
print(f"Расшифровано: {my_encryptor.decrypt_caesar(encrypted_text)}")