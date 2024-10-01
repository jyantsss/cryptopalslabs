def repeating_xor(plaintext, key):
    k_len = len(key)
    text_len = len(plaintext)
    encoded = []
    for i in range(text_len):
        encoded.append(plaintext[i] ^ key[i%k_len])
    return bytes(encoded)

def main():
    plaintext = b"Burning 'em, if you ain't quick and nimble\nI go crazy when I hear a cymbal" #b"" converts string into bytes form
    key = b"ICE"

    encoded_mssg = repeating_xor(plaintext, key)
    print(encoded_mssg.hex())

if __name__ == "__main__":
    main()