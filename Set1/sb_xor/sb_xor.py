

english_freq = "ETAOIN SHRDLU" #global definition of variable

def sb_xor(ip_bytes: bytes, key: int ):
    return bytes([b ^ key for b in ip_bytes])

def scoring(decrypted_text) -> int:
    score = 0
    for byte in decrypted_text:
        if chr(byte).upper() in english_freq:
            score+=1
    return score
        

def final_key(encoded_bytes):
    best_score = 0
    best_text = b""
    best_key = None

    for key in range(256):
        decoded_text = sb_xor(encoded_bytes, key)
        current_score = scoring(decoded_text)
        if current_score > best_score:
            best_score = current_score
            best_text = decoded_text
            best_key = key

    return best_key, best_text
    

def main():
    hex_string = "1b37373331363f78151b7f2b783431333d78397828372d363c78373e783a393b3736"
    encoded_bytes = bytes.fromhex(hex_string)
   

    key, decrypted_mssg = final_key(encoded_bytes)
    print(f"key: {key}")
    print(f"decrypted message: {decrypted_mssg}")

if __name__ == "__main__":
    main()