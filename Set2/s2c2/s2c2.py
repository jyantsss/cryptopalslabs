import base64

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# import sys
# import os
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'Set1')))
# from Set1.s1c7 import aes_decryption
# from Set1.fixe_xor import fixed_xor


def fixed_xor(b1: bytes, b2: bytes) -> bytes:
    res = []
    for a, b in zip(b1, b2): #zip(b1, b2): This combines b1 and b2 into pairs of corresponding elements.
        res.append(a ^ b)
    return bytes(res)





def aes_decryption(encrypted_mssg, key):
    cipher = AES.new(key, AES.MODE_ECB) 
    '''creates a new AES cipher object.
    AES.MODE_ECB: This specifies that the cipher should operate in ECB (Electronic Codebook) mode'''

    decrypted = cipher.decrypt(encrypted_mssg)
    return decrypted


def cbc_decrypt(cipher, key, init_vect):
    plaintext = b''
    previous_block = init_vect

    for i in range(0, len(cipher), len(key)):
        block = cipher[i:i + len(key)]

        decrypted = aes_decryption(block, key)
        xored = fixed_xor(decrypted, previous_block)
        plaintext+= xored
        previous_block = block

    return unpad(plaintext, AES.block_size)



if __name__ == "__main__":
    key = b'YELLOW SUBMARINE'   
    init_vect = b'\x00' * 16 
    with open('s2c2.txt', 'rb') as f:
       ciphertext = f.read().strip()

    ciphertext = base64.b64decode(ciphertext)

    decrypted_plaintext = cbc_decrypt(ciphertext, key, init_vect)

    print("Decrypted Plaintext:", decrypted_plaintext.decode('utf-8'))
