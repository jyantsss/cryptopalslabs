import os
import random
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Step 1: Generate a random AES key
def random_key():
    return os.urandom(16)  # 16-byte random key

# Step 2: Encryption
def encryption_oracle(input_data):
    key = random_key()
    
    prefix = os.urandom(random.randint(5, 10))  #Adds random bytes
    suffix = os.urandom(random.randint(5, 10))  #Adds random bytes
    modified_data = prefix + input_data + suffix
    
    # Decision whether to use ECB or CBC
    if random.choice([True, False]):  
        cipher = AES.new(key, AES.MODE_ECB)
        ciphertext = cipher.encrypt(pad(modified_data, AES.block_size))
    else:
        iv = os.urandom(16)  
        cipher = AES.new(key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(modified_data, AES.block_size))
       
    return ciphertext

# Step 3: Detection of the encryption mode
def detect_mode(ciphertext):
    blocks = [ciphertext[i:i+16] for i in range(0, len(ciphertext), 16)]
    
    if len(blocks) != len(set(blocks)):  
        return "ECB"
    else:
        return "CBC"

# Step 4: Checking the mode
if __name__ == "__main__":
    input_data = b"A" * 64 
    ciphertext = encryption_oracle(input_data)
    detected_mode = detect_mode(ciphertext)
    print(f"Detected Encryption Mode: {detected_mode}")
