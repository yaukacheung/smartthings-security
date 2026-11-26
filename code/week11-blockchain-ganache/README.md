# Week 11 Starter: Blockchain-Based IoT Telemetry with Ganache

This module implements an end-to-end local Ethereum IoT telemetry pipeline using **Ganache**, **Solidity (`TemperatureStorage.sol`)**, **Truffle**, a **Raspberry Pi `web3.py` publisher**, and a **React.js Web3 dashboard**.

## Quickstart

1. Start **Ganache** (`Quickstart Ethereum`) so the local RPC server listens on `http://127.0.0.1:7545`.
2. Compile and deploy `contracts/TemperatureStorage.sol` via Truffle (`truffle compile && truffle migrate --network development`) or Remix IDE, and copy the deployed contract address.
3. Publish readings from your Raspberry Pi or Linux lab VM:
   ```bash
   python3 -m venv .venv && source .venv/bin/activate
   pip install web3
   python3 rpi_blockchain_sensor.py --contract 0xYOUR_DEPLOYED_ADDRESS --count 3
   ```
4. Verify access control by running with an unauthorized account (`--account-index 1`) and confirming Ganache reverts the transaction with `Caller is not an authorized IoT sensor`.
5. Copy `App.js` into a React app (`npx create-react-app iot-dashboard && npm install web3`), set `REACT_APP_CONTRACT_ADDRESS`, and run `npm start` to view verified telemetry at `http://localhost:3000/`.
