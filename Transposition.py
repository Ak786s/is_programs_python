import math

def encrypt(text, key):

    length = len(text)
    rows = math.ceil(length / key)

    matrix = [['' for _ in range(key)] for _ in range(rows)]

    index = 0

    for i in range(rows):

        for j in range(key):

            if index < length:
                matrix[i][j] = text[index]
                index += 1
            else:
                matrix[i][j] = 'X'

    cipher = ""

    for j in range(key):

        for i in range(rows):

            cipher += matrix[i][j]

    return cipher


def decrypt(cipher, key):

    length = len(cipher)
    rows = length // key

    matrix = [['' for _ in range(key)] for _ in range(rows)]

    index = 0

    for j in range(key):

        for i in range(rows):

            matrix[i][j] = cipher[index]
            index += 1

    text = ""

    for i in range(rows):

        for j in range(key):

            text += matrix[i][j]

    return text


# Main Program

text = input("Enter plain text: ").replace(" ", "")

key = int(input("Enter key (number of columns): "))

encrypted = encrypt(text, key)

print("Encrypted Text:", encrypted)

decrypted = decrypt(encrypted, key)

print("Decrypted Text:", decrypted)