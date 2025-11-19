alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
             'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

def caesar(og_text, shift_amt, encode_decode):
    output = ""
    for letter in og_text:
        if letter in alphabet:
            if encode_decode == "encode":
                shifted_position = alphabet.index(letter) + shift_amt
                shifted_position %= len(alphabet)
                output += alphabet[shifted_position]
            elif encode_decode == "decode":
                shifted_position = alphabet.index(letter) - shift_amt
                shifted_position %= len(alphabet)
                output += alphabet[shifted_position]
        else:
            output += letter
    print(f"Here is the {encode_decode}d result: {output}\n")

# 🔁 Loop for restart
should_continue = True
while should_continue:
    direction = input("Type 'encode' to encrypt and 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n")) % 26  # prevent very large shifts

    caesar(og_text=text, shift_amt=shift, encode_decode=direction)  # ✅ call inside loop

    restart = input("Type 'yes' to go again or 'no' to exit:\n").lower()
    if restart == "no":
        should_continue = False
        print("Goodbye! 👋")
