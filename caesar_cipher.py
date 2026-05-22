# caesar_cipher.py - Client 15

def encrypt(plain_text, steps):
    output_string = ""
    for char in plain_text:
        # Mathematical modular rotation tracking logic
        if char.isupper():
            output_string = output_string + chr((ord(char) - 65 + steps) % 26 + 65)
        elif char.islower():
            output_string = output_string + chr((ord(char) - 97 + steps) % 26 + 97)
        else:
            # Leave punctuation, symbols, and spaces alone
            output_string = output_string + char
    return output_string

def decrypt(cipher_text, steps):
    # To decode, we shift backward by passing a negative step value
    return encrypt(cipher_text, -steps)

def main():
    print("■■■■■")
    print("Caesar Cipher Security Converter")
    print("■■■■■")
    
    user_msg = input("Type your raw message string here: ")
    shift_key = int(input("Type your encryption shift offset integer: "))
    
    encrypted_msg = encrypt(user_msg, shift_key)
    print("Encrypted string result: " + encrypted_msg)
    
    decrypted_msg = decrypt(encrypted_msg, shift_key)
    print("Decrypted backup verification: " + decrypted_msg)

if __name__ == '__main__':
    main()
