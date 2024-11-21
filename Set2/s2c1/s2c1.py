

def PKCS7(mssg, block_size):
    padding_len = block_size - (len(mssg)%block_size)
    padding = bytes([padding_len]*padding_len)
    return mssg + padding

if __name__ == "__main__":
    mssg = b'YELLOW SUBMARINE'
    print(PKCS7(mssg, 20))

'''padding = bytes([padding_len] * padding_len)
[padding_len]: This is a list that contains the value of padding_len. Since padding_len is 4, we get:
python
Copy code
[padding_len]  # which results in [4]
* padding_len: This repeats the list padding_len times (4 times in this case):
python
Copy code
[padding_len] * padding_len  # results in [4, 4, 4, 4]
Now we have a list:
python
Copy code
[4, 4, 4, 4]'''