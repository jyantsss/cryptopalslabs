

def PKCS7(mssg, block_size):
    padding_len = block_size - (len(mssg)%block_size)
    padding = bytes([padding_len]*padding_len)
    return mssg + padding

if __name__ == "__main__":
    mssg = b'YELLOW SUBMARINE'
    print(PKCS7(mssg, 20))