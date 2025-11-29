def caesar_cipher(text, shift, mode="encrypt"):
    result = ""

    # If decrypting, reverse the shift
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():  # Only shift letters
            base = ord('A') if char.isupper() else ord('a')
            # Shift using modular arithmetic
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            # Keep spaces, numbers, symbols as is
            result += char

    return result


# --- Main Program ---
print("=== Caesar Cipher Tool ===")
message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

choice = input("Type 'e' to Encrypt or 'd' to Decrypt: ").lower()

if choice == 'e':
    encrypted = caesar_cipher(message, shift, "encrypt")
    print("\nEncrypted Message:", encrypted)

elif choice == 'd':
    decrypted = caesar_cipher(message, shift, "decrypt")
    print("\nDecrypted Message:", decrypted)

else:
    print("Invalid choice!")