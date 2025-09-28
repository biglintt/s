# caesar.py

def caesar_encrypt(plaintext, k):
    plaintext = plaintext.upper()
    ciphertext = ""
    for ch in plaintext:
        if 'A' <= ch <= 'Z':  # chỉ xử lý chữ cái
            p = ord(ch) - ord('A')       # quy về số 0-25
            c = (p + k) % 26             # cộng k rồi mod 26
            ciphertext += chr(c + ord('A'))
        else:
            ciphertext += ch             # giữ nguyên nếu không phải chữ cái
    return ciphertext

if __name__ == "__main__":
    P = "NguyenCongHieu"
    k = 4
    C = caesar_encrypt(P, k)
    print("Plaintext :", P)
    print("k =", k)
    print("Ciphertext:", C)
