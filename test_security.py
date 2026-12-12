
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

assert w3.is_connected(), "Ganache connection failed"

contract = Web3.to_checksum_address(
    "0xCe15cEc9eCAbC9820d2fB64cfD96dfD8c371ba01"
)

passenger = w3.eth.accounts[1]

other_account = Web3.to_checksum_address(
    "0x350B620EA2D917452b4dAA074309Df09c6c0cA1D"
)

assert w3.eth.get_code(contract), "Contract not found"

passed = 0
total = 0

def test(name, signature, sender, expected, args=b""):
    global passed, total
    total += 1

    data = Web3.keccak(text=signature)[:4] + args

    try:
        w3.eth.call({
            "from": sender,
            "to": contract,
            "data": data,
            "value": 0
        })

        print(f"FAIL: {name} - Call was not rejected")

    except Exception as error:
        if expected in str(error):
            passed += 1
            print(f"PASS: {name}")
            print(f"Reason: {expected}")
        else:
            print(f"FAIL: {name}")
            print(error)

    print()


print("======================================")
print("UrbanMove Taxi - Security Testing")
print("======================================")
print("Ganache connected:", w3.is_connected())
print()

booking_id = (4).to_bytes(32, "big")
invalid_id = (999).to_bytes(32, "big")
driver_address = bytes.fromhex(other_account[2:]).rjust(32, b"\x00")

test(
    "Zero fare booking",
    "bookTaxi()",
    passenger,
    "Fare must be greater than zero"
)

test(
    "Invalid booking ID",
    "getBooking(uint256)",
    passenger,
    "Invalid booking ID",
    invalid_id
)

test(
    "Unauthorised driver registration",
    "registerDriver(address)",
    other_account,
    "Only admin can register drivers",
    driver_address
)

test(
    "Unverified driver acceptance",
    "acceptBooking(uint256)",
    other_account,
    "Driver not verified",
    booking_id
)

test(
    "Unauthorised journey completion",
    "completeJourney(uint256)",
    other_account,
    "Only passenger can confirm",
    booking_id
)

test(
    "Unauthorised booking cancellation",
    "cancelBooking(uint256)",
    other_account,
    "Only passenger can cancel",
    booking_id
)

test(
    "Journey completion before acceptance",
    "completeJourney(uint256)",
    passenger,
    "Booking not accepted",
    booking_id
)

# Additional validation tests

admin = w3.eth.accounts[0]
verified_driver = w3.eth.accounts[2]

zero_address = bytes(32)
registered_driver = bytes.fromhex(
    verified_driver[2:]
).rjust(32, b"\x00")

completed_id = (1).to_bytes(32, "big")
cancelled_id = (2).to_bytes(32, "big")

test(
    "Invalid driver address",
    "registerDriver(address)",
    admin,
    "Invalid driver address",
    zero_address
)

test(
    "Duplicate driver registration",
    "registerDriver(address)",
    admin,
    "Driver already registered",
    registered_driver
)

test(
    "Accepting completed booking",
    "acceptBooking(uint256)",
    verified_driver,
    "Booking not available",
    completed_id
)

test(
    "Accepting cancelled booking",
    "acceptBooking(uint256)",
    verified_driver,
    "Booking not available",
    cancelled_id
)

test(
    "Cancelling completed booking",
    "cancelBooking(uint256)",
    passenger,
    "Cannot cancel this booking",
    completed_id
)

test(
    "Invalid booking ID during acceptance",
    "acceptBooking(uint256)",
    verified_driver,
    "Invalid booking ID",
    invalid_id
)

test(
    "Invalid booking ID during completion",
    "completeJourney(uint256)",
    passenger,
    "Invalid booking ID",
    invalid_id
)

test(
    "Invalid booking ID during cancellation",
    "cancelBooking(uint256)",
    passenger,
    "Invalid booking ID",
    invalid_id
)

print("======================================")
print(f"Security tests passed: {passed}/{total}")
print("======================================")

raise SystemExit(0 if passed == total else 1)
