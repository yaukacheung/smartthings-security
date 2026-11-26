#!/usr/bin/env python3
"""Raspberry Pi Blockchain Telemetry Publisher (Ganache + web3.py).

Connects to a local Ganache Ethereum RPC server (default http://127.0.0.1:7545)
and writes temperature readings to the hardened TemperatureStorage contract.

Usage:
    pip install web3
    export GANACHE_RPC_URL="http://127.0.0.1:7545"
    export CONTRACT_ADDRESS="0xYourDeployedContractAddress"
    python3 rpi_blockchain_sensor.py --count 5 --interval 5
"""

import argparse
import os
import random
import time

try:
    from web3 import Web3
except ImportError as exc:
    raise SystemExit(
        "Missing dependency 'web3'. Install inside a virtualenv with: pip install web3"
    ) from exc

CONTRACT_ABI = [
    {
        "inputs": [{"internalType": "int256", "name": "_temperature", "type": "int256"}],
        "name": "storeTemperature",
        "outputs": [],
        "stateMutability": "nonpayable",
        "type": "function",
    },
    {
        "inputs": [],
        "name": "getLastTemperature",
        "outputs": [{"internalType": "int256", "name": "", "type": "int256"}],
        "stateMutability": "view",
        "type": "function",
    },
    {
        "inputs": [],
        "name": "getReadingCount",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view",
        "type": "function",
    },
]


def read_sensor_temperature() -> int:
    """Return a simulated Celsius reading; swap for DHT22/DS18B20 on Raspberry Pi."""
    return random.randint(20, 30)


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish Raspberry Pi telemetry to Ganache.")
    parser.add_argument(
        "--rpc",
        default=os.getenv("GANACHE_RPC_URL", "http://127.0.0.1:7545"),
        help="Ganache HTTP RPC endpoint",
    )
    parser.add_argument(
        "--contract",
        default=os.getenv("CONTRACT_ADDRESS", ""),
        help="Deployed TemperatureStorage contract address",
    )
    parser.add_argument(
        "--account-index",
        type=int,
        default=0,
        help="Ganache account index (0 = authorized sensor; 1 = unauthorized test)",
    )
    parser.add_argument("--count", type=int, default=3, help="Number of readings to publish")
    parser.add_argument("--interval", type=float, default=5.0, help="Seconds between readings")
    args = parser.parse_args()

    if not args.contract:
        raise SystemExit("Set CONTRACT_ADDRESS or pass --contract 0x... from Truffle/Remix deploy.")

    w3 = Web3(Web3.HTTPProvider(args.rpc))
    if not w3.is_connected():
        raise SystemExit(f"Could not connect to Ganache RPC at {args.rpc}")

    sender = w3.eth.accounts[args.account_index]
    contract = w3.eth.contract(
        address=Web3.to_checksum_address(args.contract),
        abi=CONTRACT_ABI,
    )

    print(f"Connected to {args.rpc} | Sender: {sender} | Contract: {args.contract}")
    for idx in range(1, args.count + 1):
        temp = read_sensor_temperature()
        tx_hash = contract.functions.storeTemperature(temp).transact({"from": sender})
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        latest = contract.functions.getLastTemperature().call()
        total = contract.functions.getReadingCount().call()
        print(
            f"[{idx}/{args.count}] Stored {temp} C | tx={receipt.transactionHash.hex()[:18]}... "
            f"| on-chain latest={latest} C | total_readings={total}"
        )
        if idx < args.count:
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
