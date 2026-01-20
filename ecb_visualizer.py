import os
from PIL import Image
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

def encrypt_image(input_path, output_path, mode_name):
    # 1. Convert to BMP (uncompressed) to ensure 1 pixel = 3 or 4 bytes directly
    # We use BMP because it has a simple header and uncompressed body.
    img = Image.open(input_path)
    bmp_path = "temp.bmp"
    img.save(bmp_path, "BMP")

    with open(bmp_path, "rb") as f:
        data = f.read()

    # BMP Header is usually 54 bytes, but can vary. 
    # For simplicity in this PoC, we'll just skip the first 54 bytes which is standard for Windows V3 BMP.
    # A more robust script would parse the offset from bytes 10-14.
    header_size = 54
    header = data[:header_size]
    body = data[header_size:]

    # Pad the body to be a multiple of 16 bytes (AES block size)
    padder = padding.PKCS7(128).padder()
    padded_body = padder.update(body) + padder.finalize()

    # Key (must be 16, 24, or 32 bytes)
    key = b"0123456789ABCDEF" 
    
    if mode_name == "ECB":
        cipher = Cipher(algorithms.AES(key), modes.ECB(), backend=default_backend())
    elif mode_name == "CBC":
        iv = os.urandom(16)
        cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    
    encryptor = cipher.encryptor()
    encrypted_body = encryptor.update(padded_body) + encryptor.finalize()

    # We need to truncate or pad the encrypted body back to match the original size 
    # if we want to try to open it as a valid BMP, OR we just write it out.
    # However, if we change the file size, the BMP header might be invalid.
    # For the visual effect, we usually just overwrite the pixel data.
    # Since padding added bytes, let's just take the first N bytes to match original length.
    # This might corrupt the last few pixels but the image will render.
    
    final_body = encrypted_body[:len(body)]

    with open(output_path, "wb") as f:
        f.write(header + final_body)
    
    print(f"[+] Encrypted {input_path} using {mode_name} -> {output_path}")

    # Clean up temp
    if os.path.exists(bmp_path):
        os.remove(bmp_path)

if __name__ == "__main__":
    # Ensure we look for input.png in the same directory as the script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, "input.png")
    
    if not os.path.exists(input_file):
        print(f"[-] Error: {input_file} not found.")
    else:
        output_ecb = os.path.join(script_dir, "ecb_output.bmp")
        output_cbc = os.path.join(script_dir, "cbc_output.bmp")
        encrypt_image(input_file, output_ecb, "ECB")
        encrypt_image(input_file, output_cbc, "CBC")
        print(f"[*] Done. Check {output_ecb} and {output_cbc}")
