#!/bin/python

def fixed_xor(b1: bytes, b2: bytes) -> bytes:
    res = []
    for a, b in zip(b1, b2):
        res.append(a ^ b)
    return bytes(res)

def main():
    arg1 = bytes.fromhex('1c0111001f010100061a024b53535009181c')
    arg2 = bytes.fromhex('686974207468652062756c6c277320657965')
    res = fixed_xor(arg1, arg2)
    print(res.hex())

if __name__ == "__main__":
    main()