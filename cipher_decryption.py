alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

text=input("Type your message to decode :\n").lower()
shift=int(input("Type the shift number:\n"))

def decrypt(og_text,shift_amt):
    output_text=""
    for letter in og_text:
        shifted_position = alphabet.index(letter) - shift_amt
        shifted_position %= len(alphabet)
        output_text+= alphabet[shifted_position]

    print(f"Here is decoded result: {output_text}")

decrypt(og_text=text,shift_amt=shift)

