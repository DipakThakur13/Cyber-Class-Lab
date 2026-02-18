from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

if w3.is_connected():
    print("Connected to Ganache")
    print("Accounts:", w3.eth.accounts)
else:
    print("Connection failed")
