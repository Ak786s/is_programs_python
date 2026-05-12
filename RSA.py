#install required library  :  pip install pycryptodome
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Input from user
text = input("Enter Plain Text: ")

# Generate RSA Key Pair
key = RSA.generate(2048)

public_key = key.publickey()
private_key = key

# Create cipher for encryption
encrypt_cipher = PKCS1_OAEP.new(public_key)

# Encrypt
encrypted_bytes = encrypt_cipher.encrypt(text.encode('utf-8'))

# Convert encrypted data to Base64 string
encrypted_text = base64.b64encode(encrypted_bytes).decode('utf-8')

print("Encrypted:", encrypted_text)

# Create cipher for decryption
decrypt_cipher = PKCS1_OAEP.new(private_key)

# Decrypt
decrypted_bytes = decrypt_cipher.decrypt(
    base64.b64decode(encrypted_text)
)

decrypted_text = decrypted_bytes.decode('utf-8')

print("Decrypted:", decrypted_text)