english_freq = "ETAOIN SHRDLU"  # Global definition of variable

def sb_xor(ip_bytes: bytes, key: int):
    return bytes([b ^ key for b in ip_bytes])

def scoring(decrypted_text) -> int:
    score = 0
    for byte in decrypted_text:
        if chr(byte).upper() in english_freq:
            score += 1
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

def best_line_detection(file_path):
    best_score = 0
    best_line = ""
    best_decrypted_text = b""
    best_key = None
    
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            encoded_bytes = bytes.fromhex(line)
            key, decrypted_text = final_key(encoded_bytes)
            current_score = scoring(decrypted_text)
            if current_score > best_score:
                best_score = current_score
                best_line = line
                best_decrypted_text = decrypted_text
                best_key = key
    
    return best_line, best_key, best_decrypted_text

def main():
    file_path = "sc_xor.txt" 
    best_line, best_key, best_decrypted_text = best_line_detection(file_path)
    print(f"Best line: {best_line}")
    print(f"Key: {best_key}")
    print(f"Decrypted message: {best_decrypted_text}")

if __name__ == "__main__":
    main()
