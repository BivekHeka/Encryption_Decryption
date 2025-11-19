alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

text=input("Type your message to encode :\n").lower()
shift=int(input("Type the shift number:\n"))

def encrypt(og_text,shift_amt):
    cipher_text=""

    for letter in og_text:
        shifted_position= alphabet.index(letter) + shift_amt
        shifted_position %= len(alphabet)
        cipher_text+= alphabet[shifted_position]

    print(f"Here is the encoded result: {cipher_text}")

encrypt(og_text=text,shift_amt=shift)