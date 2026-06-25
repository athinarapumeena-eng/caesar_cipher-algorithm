def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char

    return result


# Main program
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

encrypted_text = caesar_cipher(message, shift, "encrypt")
print("Encrypted Text:", encrypted_text)

decrypted_text = caesar_cipher(encrypted_text, shift, "decrypt")
print("Decrypted Text:", decrypted_text)