# Week 11 Lab: Verifying Signed OTA Manifests and Ganache Blockchain Telemetry

**Aligned Reading:** [Chapter 9](../../chapters/09-iot-cloud-backends-and-ota-updates.md)  
**Companion Slides:** [Week 11 Lab Deck (PPTX)](week-11-lab.pptx)  
**Starter Code:** `student/code/week11-signed-ota/` and `student/code/week11-blockchain-ganache/`

## Learning Objectives

- Generate an Ed25519 signing key pair and verify a structured OTA firmware manifest with SHA-256 integrity and monotonic anti-rollback protection.
- Deploy a hardened Solidity smart contract (`TemperatureStorage.sol`) onto a local **Ganache** Ethereum testnet using Truffle or Remix IDE.
- Publish temperature telemetry from a Raspberry Pi Python `web3.py` client, verify `onlyAuthorizedSensor` access-control enforcement, and read verified state in a React.js dashboard.
- Compare IaaS vs. PaaS cloud controls and evaluate off-chain encrypted storage with Merkle-root anchoring against raw on-chain logging.

## Environment & Prerequisites

- Lab VM or Raspberry Pi with Python 3.9+, `openssl` CLI, **Ganache** (`http://127.0.0.1:7545`), Node.js (v20+), **Truffle** (`npm install -g truffle`), and Python `web3` (`pip install web3`).

## Lab Tasks

### Task 1: Create and Verify a Signed OTA Manifest

1. Using `student/code/week11-signed-ota/verify_ota_manifest.py`, create an Ed25519 key pair, compute the SHA-256 digest of `firmware-v2.bin`, and sign `manifest-v2.json` (`model`, `security_version: 2`, `sha256`, `expires_utc`).
2. Confirm valid updates pass while a 1-byte tampered payload fails SHA-256 verification before flashing.

### Task 2: Anti-Rollback Downgrade Enforcement

1. Advance the simulated hardware monotonic counter to version `2`.
2. Replay a legitimately signed `manifest-v1.json` (`security_version: 1`) and verify the installer blocks the downgrade.

### Task 3: Deploy and Harden a Ganache Blockchain IoT Pipeline

1. Start **Ganache** (`Quickstart Ethereum`) and confirm the RPC server listens on `http://127.0.0.1:7545`.
2. Inspect `student/code/week11-blockchain-ganache/contracts/TemperatureStorage.sol` and `migrations/2_deploy_contracts.js`, then run `truffle compile && truffle migrate --network development` (or deploy via Remix IDE) and record the deployed contract address.
3. Run `rpi_blockchain_sensor.py --contract <ADDRESS> --account-index 0 --count 3` to publish temperature readings from the authorized Raspberry Pi account and confirm each transaction receipt in Ganache.
4. Run `rpi_blockchain_sensor.py --contract <ADDRESS> --account-index 1 --count 1` and verify that the smart contract reverts the unauthorized write (`Caller is not an authorized IoT sensor`).
5. Load `student/code/week11-blockchain-ganache/App.js` in a React app (`npx create-react-app iot-dashboard && npm install web3`)—verifying valid lowercase JS `true`/`false` ABI booleans—and confirm `http://localhost:3000/` displays the latest verified temperature and reading count.
6. Document two production scenarios where off-chain encrypted databases + periodic SHA-256 Merkle-root anchoring outperform raw on-chain sensor logging (and note why **Sepolia** replaces deprecated Goerli for public testnet staging).

## Verification Checklist

- Valid v2 OTA passes; tampered images and validly signed v1 downgrades are blocked.
- `TemperatureStorage.sol` accepts authorized `accounts[0]` writes, rejects unauthorized `accounts[1]` writes, and renders live state in the React dashboard.
- Off-chain Merkle-root anchoring and cloud Thing policy trade-offs are documented clearly.
