# Quiz 2 Study Guide (Chapters 7–9)

**Format:** Short Multiple-Choice Quiz (Week 11)  
**Coverage:** MQTT mTLS, CoAP/OSCORE, JWT/OAuth/RBAC, Matter, Smart Hubs, Raspberry Pi APIs + NGINX, Cloud Models, Signed OTA, and Ganache Blockchain Telemetry.

## Core Topics to Review

- Mosquitto MQTT over TLS (port 8883): OpenSSL CA/server/client certificates, `allow_anonymous false`, `require_certificate true`, `use_identity_as_username true`, and per-device topic ACLs.
- CoAP over UDP (RFC 7252) reflection risks, DTLS 1.3, and end-to-end OSCORE.
- OAuth 2.0, JWT (`header.payload.signature`, `dotenv` secrets, expiration), RBAC, and Matter DAC/PASE/CASE/Fabrics.
- Hardening Raspberry Pi Node.js (Hapi.js/Express) + MongoDB APIs: preventing NoSQL injection, Mass Assignment, Reflected/Stored/DOM XSS, open CORS, and stack-trace leaks with **Joi** / `express-validator`, **Helmet.js**, JWT middleware, and rate limiting.
- **NGINX** reverse proxy hardening: HTTP->HTTPS 301, TLS/HSTS, `X-Content-Type-Options: nosniff`, `limit_except GET POST`, IP allowlists, and RPi `/heartbeat` monitoring.
- Cloud IaaS vs. PaaS (AWS IoT Core / Device Defender) vs. SaaS, BOLA remediation, Ed25519 signed OTA manifests, monotonic anti-rollback counters, and dual A/B partitions.
- Blockchain for IoT: block headers/Merkle roots, full vs. light nodes, PoW/PoS/DPoS, Blockchain vs. Traditional DB trade-offs, local **Ganache** (`127.0.0.1:7545`), hardened Solidity `TemperatureStorage.sol` (`onlyAuthorizedSensor`), Truffle/Remix/Hardhat deployment, Raspberry Pi `web3.py`, React.js `web3.js` (lowercase `true`/`false` ABI), **Sepolia** testnet, and off-chain encrypted storage + Merkle-root anchoring.
