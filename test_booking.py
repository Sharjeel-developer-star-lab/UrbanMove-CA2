from web3 import Web3

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

assert w3.is_connected(), "Ganache connection failed"
print("Connected to Ganache:", w3.is_connected())

# Deployed smart contract
contract_address = Web3.to_checksum_address(
    "0xCe15cEc9eCAbC9820d2fB64cfD96dfD8c371ba01"
)

# Display Ganache accounts
accounts = w3.eth.accounts

for index, account in enumerate(accounts):
    print(index, account)

print("Contract address:", contract_address)
print("Contract balance:", w3.eth.get_balance(contract_address))

# Select passenger account
passenger = accounts[1]

# Book taxi with 1 test ETH
tx_hash = w3.eth.send_transaction({
    "from": passenger,
    "to": contract_address,
    "value": w3.to_wei(1, "ether"),
    "data": "0xe8dbfb58",
    "gas": 300000
})

# Wait for transaction confirmation
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("\n--- Taxi Booking ---")
print("Passenger:", passenger)
print("Transaction hash:", tx_hash.hex())
print("Booking successful:", receipt.status == 1)
print("Contract balance:",
      w3.from_wei(w3.eth.get_balance(contract_address), "ether"),
      "ETH")