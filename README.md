 # UrbanMove-CA2

 # Blockchain-Based Taxi Booking and Payment System

 # Project Overview

This project was developed as part of my Distributed Digital Transactions CA2 assignment at CCT College Dublin.

The main aim of this project is to explore how blockchain technology can improve taxi bookings and fare payments for UrbanMove Taxi Services. I developed a Solidity smart contract that allows passengers to book a taxi, verified drivers to accept bookings, and payments to be released once a passenger confirms that the journey has been completed.

The project was developed and tested on a local Ganache blockchain without using real cryptocurrency.

 # Technologies Used

- Solidity: Smart contract development.
- Remix IDE: Contract compilation, deployment and testing.
- Ganache: Local blockchain environment.
- MetaMask: Wallet connection and transaction confirmation.
- Python and Web3.py: Blockchain interaction and automated testing.
- Bash: Automation of the booking test.
- Visual Studio Code: Code development and file management.
- Git and GitHub: Version control and project documentation.

 # Main Features

The smart contract supports the following operations:

- Registering drivers through an administrator account.
- Creating taxi bookings with an upfront fare payment.
- Allowing verified drivers to accept bookings.
- Holding passenger payments until journey completion.
- Releasing the fare to the driver after passenger confirmation.
- Cancelling eligible bookings and refunding passengers.
- Viewing booking details and the smart contract balance.
- Preventing unauthorised actions through contract validation checks.

 # Project Structure

| File | Purpose |
|---|---|
| `UrbanMoveTaxi.sol` | Contains the main smart contract and booking logic. |
| `test_booking.py` | Tests blockchain connectivity and taxi booking transactions using Python. |
| `test_security.py` | Checks whether the smart contract correctly rejects invalid and unauthorised actions. |
| `run_tests.sh` | Automates the execution of the Python booking test. |
| `README.md` | Provides an overview of the project and instructions for running it. |

 # How to Run the Project

1. Start Ganache using the local RPC endpoint `http://127.0.0.1:8545`.
2. Connect MetaMask to the local Ganache network.
3. Open `UrbanMoveTaxi.sol` in Remix IDE.
4. Compile the contract using Solidity 0.8.20 and deploy it to Ganache.
5. Update the contract address in the Python scripts if a new contract is deployed.
6. Install the required Python library:

   `pip install web3`

7. Run the Python booking test:

   `python test_booking.py`

8. Run the automated security tests:

   `python test_security.py`

9. Run the shell script through Git Bash:

   `bash run_tests.sh`

The security tests depend on the accounts, booking IDs and booking status used during testing. These values may need to be updated when running the project on a fresh blockchain.

 # Testing and Results

During development, I used Remix IDE, MetaMask and Python to test the behaviour of the smart contract. I also checked how the contract responds to invalid inputs and unauthorised actions.

The following automated security tests were completed:

| Test Scenario | Result |
|---|---|
| Booking with zero fare | Passed |
| Invalid booking ID | Passed |
| Unauthorised driver registration | Passed |
| Booking acceptance by an unverified driver | Passed |
| Unauthorised journey completion | Passed |
| Unauthorised booking cancellation | Passed |
| Journey completion before driver acceptance | Passed |

Overall automated security testing result: 7 out of 7 tests passed.
Additional automated validation tests were performed, bringing the total security testing result to 15 out of 15 passed.

These results show that the contract correctly rejected the tested invalid operations and enforced the expected access restrictions.

 # Limitations and Future Improvements

Although the prototype demonstrates how blockchain can support taxi bookings and payments, it is not a complete commercial taxi application.

Further improvements could include a passenger and driver interface, integration with existing taxi management systems, improved driver identity verification and a dispute resolution process.

Additional security auditing and privacy measures would also be necessary before using the system in a real-world environment, particularly when handling passenger information and complying with data protection regulations.

 # Conclusion

Developing this project helped me understand how smart contracts can automate transactions and enforce rules between different users. It also demonstrated the practical benefits of blockchain in payment transparency, transaction integrity and accountability.

The prototype provides a starting point for exploring how blockchain could be integrated into existing taxi services.

