import base64

def hex2b64(hex_str):

    binary = bytes.fromhex(hex_str)
    return base64.b64encode(binary).decode()

'''Without Decoding: You get a bytes object (b'SGVsbG8gV29ybGQh').
   With Decoding: You get a string ('SGVsbG8gV29ybGQh').'''

def main():
    hex_str = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"
    base64result = hex2b64(hex_str)
    print(base64result)

if __name__ == "__main__":
    main()