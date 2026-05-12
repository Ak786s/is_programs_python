# Information Security Practical

input_string = "Hello World"

print("Original String:", input_string)

and_result = ""
xor_result = ""

for ch in input_string:

    # AND operation with 127
    and_char = chr(ord(ch) & 127)
    and_result += and_char

    # XOR operation with 127
    xor_char = chr(ord(ch) ^ 127)
    xor_result += xor_char

print("After AND with 127:", and_result)
print("After XOR with 127:", xor_result)