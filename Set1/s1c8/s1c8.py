def ecb_detection(encoded_mssg):
    detected_ecb =[]

    for i, line  in enumerate(encoded_mssg):
        b_mssg = bytes.fromhex(line.strip())
        blocks = [b_mssg[i:i+16] for i in range(0,len(b_mssg),16)]
        unique_blocks = set(blocks)

        if len(unique_blocks) < len(blocks):
            detected_ecb.append(i)

    return detected_ecb
    
def main():
    with open('s1c8.txt', 'r') as f:
        encrypted = f.readlines()

    result = ecb_detection(encrypted)
    print(f"Lines encrypted with ECB (0-indexed): {result}")
    if result:
        print(f"ECB encrypted line: {encrypted[result[0]]}")

if __name__ == "__main__":
    main()