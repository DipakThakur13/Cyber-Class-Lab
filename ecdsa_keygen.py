from eth_account import Account

acct = Account.create()

print("Private Key:", acct.key.hex())
print("Public Address:", acct.address)
