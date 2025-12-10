from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# ------------------------------------------------------------
# PKCS7 Padding Fonksiyonları
# AES blok boyutu 16 byte olduğu için eksik bloklar doldurulur.
# ------------------------------------------------------------

def pad(data: bytes) -> bytes:
    padding_len = 16 - (len(data) % 16)
    return data + bytes([padding_len]) * padding_len

def unpad(data: bytes) -> bytes:
    padding_len = data[-1]
    return data[:-padding_len]


# ------------------------------------------------------------
# AES CBC Şifreleme İşlemi
# Dönen değer: IV + Ciphertext (binary format)
# ------------------------------------------------------------

def aes_encrypt(plaintext: str, key: bytes) -> bytes:
    plaintext_bytes = pad(plaintext.encode('utf-8'))

    #AES CBC için rastgele 16 byte IV oluşturulur.
    iv = get_random_bytes(16)

    #CBC modunda AES nesnesi oluşturulur.
    cipher = AES.new(key, AES.MODE_CBC, iv)

    #Şifreleme işlemi.
    ciphertext = cipher.encrypt(plaintext_bytes)

    #Binary formatta IV + ciphertext döndürülür.
    return iv + ciphertext


# ------------------------------------------------------------
# AES CBC Şifre Çözme İşlemi
# ------------------------------------------------------------

def aes_decrypt(cipher_bin: bytes, key: bytes) -> str:
    #İlk 16 byte = IV
    iv = cipher_bin[:16]

    #Devamı = gerçek şifreli veri
    encrypted_data = cipher_bin[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(encrypted_data)

    #Padding kaldırılır → düz metin elde edilir.
    return unpad(decrypted).decode('utf-8')


# ------------------------------------------------------------
# Ana Program
# Şifreleme, binary çıktı oluşturma ve doğrulama yapılır.
# ------------------------------------------------------------

if __name__ == "__main__":
    #AES-128 için 16 byte anahtar üretilir
    key = get_random_bytes(16)

    message = "AES şifreleme örneği başarılı!"

    #Şifreleme işlemi
    cipher_bin = aes_encrypt(message, key)

    #Şifreli data binary dosyaya kaydedilir
    with open("aes_output.bin", "wb") as f:
        f.write(cipher_bin)

    #Aynı binary dosyadan geri çözme testi
    decrypted_text = aes_decrypt(cipher_bin, key)

    print("Anahtar (hex):", key.hex())
    print("aes_output.bin oluşturuldu.")
    print("Çözülen metin:", decrypted_text)
