# Secure File Encryption CLI — Full Version

This project is an upgraded secure file encryption CLI implementing the course requirements:
- AES-256-GCM for symmetric encryption (hybrid scheme)
- RSA-2048 for key encapsulation and digital signatures
- PBKDF2-HMAC-SHA256 for password-based key derivation
- Hybrid file format: RSA-encrypted file-key + optional password protection + AES-GCM ciphertext
- CLI commands: generate-keys, encrypt, decrypt, sign, verify

## Quick start

```bash
pip install -r requirements.txt
python main.py generate-keys
python main.py encrypt input.txt secret.bin --receiver-pub keys/public.pem
python main.py decrypt secret.bin out.txt --private keys/private.pem
python main.py sign input.txt sig.bin --private keys/private.pem
python main.py verify input.txt sig.bin --public keys/public.pem
```

See `docs/` for architecture and security details.
