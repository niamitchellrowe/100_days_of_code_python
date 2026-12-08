from cipher_logo import logo
print(logo)

alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1)]

# print(alphabet) - testing alphabet works

should_continue = True

# direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
# text = input("Type your message:\n").lower()
# shift = int(input("Type your shift number:\n"))

def caesar(direction, text, shift):
    output_text = ""
    if direction == 'encode':


        # my encrypt function - encoding text
        def encrypt(text, shift):
            cipher_text = ""
            if direction == 'encode':
                for letter in text:
                    if letter not in alphabet:
                        cipher_text += letter
                    else:
                        letter_position = alphabet.index(letter)
                        answer = letter_position + shift
                        answer %= len(alphabet)
                        cipher_text += alphabet[answer]
                        # print(ciper_text, end="")  - used to check output - debugging
                print(f"Here is the encoded result: {cipher_text}")


        encrypt(text=text, shift=shift)

    elif direction == 'decode':
        def decrypt(text, shift):
            hidden_text = ""
            if direction == "decode":
                for letter in text:
                    if letter not in alphabet:
                        hidden_text += letter
                    else:
                        letter_position = alphabet.index(letter)
                        answer = letter_position - shift
                        answer %= len(alphabet)
                        hidden_text += alphabet[answer]
                print(f"Here is the decoded text: {hidden_text}")

        decrypt(text=text, shift=shift)


    else:
        print("Error, please check spelling. Type either 'encode' or 'decode' to get started.")

should_continue = True

while should_continue:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type your shift number:\n"))


    caesar(direction, text, shift)

    go_again = input("do you want to go again? enter 'yes' or 'no'?").lower()

    if go_again == "yes":
        should_continue = True
    else:
        should_continue = False
        print("Cipher complete")


