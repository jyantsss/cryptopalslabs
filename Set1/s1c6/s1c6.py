import base64
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'sb_xor')))

from sb_xor import final_key

def hamming_distance(bytes1, bytes2): #bytes1 and bytes2 are the bytes sequences
    distance = 0
    for b1, b2 in zip(bytes1, bytes2): #b1 and b2 are each byte in byte sequences
        diff = b1 ^ b2
        distance += bin(diff).count('1') #calculates the number of 1 in a byte of diff
    return distance

def find_keysize(encrypted_bytes, min_keysize=2, max_keysize=40):
    min_hm_dist = float('inf')
    key_length = None
    
    for keysize in range(min_keysize, max_keysize + 1):
        distances = []
        blocks = []
        for i in range(0, keysize * 4, keysize):
            block = encrypted_bytes[i:i+keysize]
            blocks.append(block)

        for i in range(4):
            for j in range(i+1, 4):
                distances.append(hamming_distance(blocks[i], blocks[j])/ keysize)

        average_dist = sum(distances)/len(distances)
        if average_dist < min_hm_dist:
            min_hm_dist = average_dist
            key_length = keysize

    print(f"key: {key_length} ==> Distance: {min_hm_dist}")
    return key_length

def transpose_blocks(blocks, keysize):
    transposed = []
    for i in range(keysize):
        transposed.append(bytes(block[i] for block in blocks if i < len(block)))
    return transposed

def decrypt_repeating_key_xor(encrypted_bytes):
    # Step 1: Find the keysize
    keysize = find_keysize(encrypted_bytes)
    print(f"Most likely keysize: {keysize}")
    
    # Step 2: Break the ciphertext into blocks of keysize length
    blocks = [encrypted_bytes[i:i+keysize] for i in range(0, len(encrypted_bytes), keysize)]
    
    # Step 3: Transpose the blocks
    transposed_blocks = transpose_blocks(blocks, keysize)
    
    # Step 4: Decrypt each transposed block using single-byte XOR
    key = []
    for block in transposed_blocks:
        key_byte, _ = final_key(block)
        key.append(key_byte)

    key = bytes(key)
    print(f"Decryption key: {key.decode()}")

    # Step 5: Decrypt the ciphertext using the repeating key
    decrypted_message = bytes([b ^ key[i % len(key)] for i, b in enumerate(encrypted_bytes)])
    return decrypted_message


if __name__ == "__main__":
    # Step 1: Read the encrypted file
    assert hamming_distance(b'this is a test', b'wokka wokka!!!')

    with open('s1c6.txt', 'rb') as f:
        encrypted_data = base64.b64decode(f.read())  

    # Step 2: Decrypt the repeating-key XOR encrypted text
    decrypted_message = decrypt_repeating_key_xor(encrypted_data)
    
    # Step 3: Print the decrypted message
    print(f"Decrypted message:\n{decrypted_message.decode()}")
