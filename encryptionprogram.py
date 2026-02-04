import string
import random


chars= " "+ string.ascii_letters + string.digits+string.punctuation
chars=list(chars)
key =chars.copy()

random.shuffle(key)


#print(f"chars:{chars}")
#print(f"keys:{key}")
def encrypt():
    plain_text=input("Enter text you want to encrypt:")
    encrypted_text=""

    for letter in plain_text:
        index=chars.index(letter)
        encrypted_text+=key[index]
    print(f"original message: {plain_text}")
    print(f"encrypted message: {encrypted_text}")

def decrypt():
    decrypt_text=input("Enter text you want to decrypt:")
    plain_text=""

    for letter in decrypt_text:
        index=key.index(letter)
        plain_text+=chars[index]
    print(f"original message: {decrypt_text}")
    print(f"decrypted message: {plain_text}")



choice=input("Would you like to encrypt or decrypt a message:").lower()
if choice=='encrypt':
    encrypt()
else :
    decrypt()



    



    

    
    

    





      
      


