from eth_account import Account
from eth_account.messages import encode_defunct
from web3 import Web3

# Ganache private key
private_key = "0x416fda3a40838f1c10b9cac718ad56583531ca7d8d100b22d1c9fd8f0e7100ec"
account = Account.from_key(private_key)

message = "Blockchain Signature Test"
msg = encode_defunct(text=message)

# Sign message
signed_message = Account.sign_message(msg, private_key)

print("Signature:", signed_message.signature.hex())

# Recover address
recovered_address = Account.recover_message(msg, signature=signed_message.signature)

print("Signer Address:", account.address)
print("Recovered Address:", recovered_address)

if recovered_address == account.address:
    print("Signature verified successfully!")
else:
    print("Verification failed.")
