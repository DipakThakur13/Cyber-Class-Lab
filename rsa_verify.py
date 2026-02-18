from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

message = b"This is a secure message"

# Load public key
with open("rsa_public.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

# Load signature
with open("message.sig", "rb") as f:
    signature = f.read()

try:
    public_key.verify(
        signature,
        message,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )
    print("Signature verified: Message is authentic.")
except Exception:
    print("Signature verification failed!")
