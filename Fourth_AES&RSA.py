# First run this --> pip install pycryptodome

# crypto_demo.py
# Requires: pycryptodome (pip install pycryptodome)

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes

# --- tiny helpers ---
def pad(b):
    p = AES.block_size - (len(b) % AES.block_size)
    return b + bytes([p]) * p

def unpad(b):
    return b[:-b[-1]]

# --- AES (symmetric) ---
def aes_demo():
    key = get_random_bytes(16)           # 128-bit key
    iv = get_random_bytes(16)            # 16-byte IV for CBC
    msg = b"Secret message for AES"     # plaintext (bytes)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    ct = cipher.encrypt(pad(msg))

    # decrypt
    dec = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(dec.decrypt(ct))

    print("AES key length", len(key))
    print("AES iv length", len(iv))
    print("AES plaintext", msg)
    print("AES ciphertext (first 16 bytes)", ct[:16])
    print("AES decrypted", pt)

# --- RSA (asymmetric) ---
def rsa_demo():
    key = RSA.generate(2048)
    pub = key.publickey()
    msg = b"Secret message for RSA"

    # encrypt with public key
    c = PKCS1_OAEP.new(pub).encrypt(msg)
    # decrypt with private key
    m = PKCS1_OAEP.new(key).decrypt(c)

    print("RSA key size", key.size_in_bits())
    print("RSA plaintext", msg)
    print("RSA ciphertext (first 16 bytes)", c[:16])
    print("RSA decrypted", m)

if __name__ == "__main__":
    aes_demo()
    print("-----")
    rsa_demo()
