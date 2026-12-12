
#!/bin/bash

set -e

cd "$(dirname "$0")"

echo "=================================="
echo "UrbanMove Taxi - Blockchain Test"
echo "=================================="

echo "Checking Ganache connection..."

python -c "from web3 import Web3; w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545')); assert w3.is_connected(), 'Ganache connection failed'; print('Ganache connected successfully')"

echo "Running Python taxi booking test..."

python test_booking.py

echo "Python booking test execution finished."
echo "=================================="
