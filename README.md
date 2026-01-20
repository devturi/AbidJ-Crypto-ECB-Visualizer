# Cryptographic Misuse Visualization (ECB vs CBC)
**Student:** Abid Jamal  
**Subject:** Applied Cryptography  
**Lab:** Block Cipher Modes of Operation

## Project Description
Created for the "Applied Crypto" module during my Masters. The goal was to visually demonstrate why `AES-ECB` is insufficient for preserving data confidentiality when patterns exist in the plaintext. I wrote this script to process bitmap data and render the encrypted output for comparison.
This project demonstrates why the **Electronic Codebook (ECB)** mode of operation is insecure for data with patterns (like images or text). Unlike **Cipher Block Chaining (CBC)**, ECB encrypts identical plaintext blocks into identical ciphertext blocks, preserving the underlying patterns.

## Files
*   `ecb_visualizer.py`: A script that takes an image, converts it to BMP, and encrypts the pixel data using AES-ECB and AES-CBC.
*   `input.png`: The source image (e.g., a penguin).
*   `ecb_output.bmp`: The result of ECB encryption (patterns visible).
*   `cbc_output.bmp`: The result of CBC encryption (pseudo-random noise).

## How to Run

### Prerequisites
```bash
pip install cryptography pillow
```

### Run the Visualization
```bash
python ecb_visualizer.py
```

### Verify
Open the generated `.bmp` files.
*   **ECB Output**: You should still clearly see the shape of the penguin/object, because the white background blocks all encrypt to the same "encrypted white" block, and the black pixels encrypt to "encrypted black".
*   **CBC Output**: Should look like static/snow.

## Key Learnings
*   **Mode Matters**: Strong algorithms (AES) are useless if used with the wrong mode (ECB).
*   **Pattern Leakage**: ECB leaks information about the plaintext structure.
*   **Always use IVs**: CBC and GCM use Initialization Vectors (IVs) to ensure identical plaintexts produce different ciphertexts.
