#install required library  :  pip install pycryptodome

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64

# Input from user
text = input("Enter Plain Text: ")
key = input("Enter 16-character Key: ")

# Convert key to bytes
key_bytes = key.encode('utf-8')

# Create AES cipher
cipher = AES.new(key_bytes, AES.MODE_ECB)

# Encrypt
encrypted_bytes = cipher.encrypt(pad(text.encode('utf-8'), AES.block_size))

# Convert encrypted data to Base64 string
encrypted_text = base64.b64encode(encrypted_bytes).decode('utf-8')

print("Encrypted:", encrypted_text)

# Decrypt
decrypted_bytes = cipher.decrypt(base64.b64decode(encrypted_text))

decrypted_text = unpad(decrypted_bytes, AES.block_size).decode('utf-8')

print("Decrypted:", decrypted_text)