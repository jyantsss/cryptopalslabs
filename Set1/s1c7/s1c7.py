'''AES in ECB mode
The Base64-encoded content in this file has been encrypted via AES-128 in ECB mode under the key

"YELLOW SUBMARINE".
(case-sensitive, without the quotes; exactly 16 characters; I like "YELLOW SUBMARINE" because 
it's exactly 16 bytes long, and now you do too).'''

import base64
from Crypto.Cipher import AES

def aes_decryption(encrypted_mssg, key):
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(encrypted_mssg)
    return decrypted

def main():
    key = b'YELLOW SUBMARINE'
    with open('s1c7.txt', 'r') as f:
        encrypted_mssg = base64.b64decode(f.read())
        decrypted_mssg = aes_decryption(encrypted_mssg, key)
        print(decrypted_mssg.decode("utf-8"))

if __name__ == "__main__":
    main()