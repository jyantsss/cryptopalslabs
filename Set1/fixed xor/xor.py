

def fixed_xor(b1: bytes, b2: bytes) -> bytes:
    res = []
    for a, b in zip(b1, b2): #zip(b1, b2): This combines b1 and b2 into pairs of corresponding elements.
        res.append(a ^ b)
    return bytes(res)

def main():
    arg1 = bytes.fromhex('1c0111001f010100061a024b53535009181c')
    arg2 = bytes.fromhex('686974207468652062756c6c277320657965')
    res = fixed_xor(arg1, arg2)
    print(res.hex())

    

if __name__ == "__main__":
    main()

'''Consider the first few bytes from b1 and b2:

b1 = b'\x1c\x01\x11\x00\x1f\x01\x01\x00\x06\x1a\x02\x4b\x53\x53\x50\x09\x18\x1c'
b2 = b'hit the bull's eye' (in bytes, b'h\x69\x74\x20\x74\x68\x65\x20\x62\x75\x6c\x6c\x27\x73\x20\x65\x79\x65')
First few iterations:

Iteration 1:

a = 0x1c, b = 0x68
a ^ b = 0x1c ^ 0x68 = 0x74
res = [0x74]
Iteration 2:

a = 0x01, b = 0x69
a ^ b = 0x01 ^ 0x69 = 0x68
res = [0x74, 0x68]
Iteration 3:

a = 0x11, b = 0x74
a ^ b = 0x11 ^ 0x74 = 0x65
res = [0x74, 0x68, 0x65]
And so on, until all bytes have been processed.

Hexadecimal (base 16) uses digits from 0 to 9 and letters from A to F (or a to f) to represent values. Each hexadecimal digit represents 4 bits (a nibble).

For example:

1c in hex represents:
1 is 0001 in binary
c is 1100 in binary
So, 1c in binary is 00011100
'''