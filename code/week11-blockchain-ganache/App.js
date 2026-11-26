import React, { useEffect, useState } from "react";
import Web3 from "web3";

/**
 * React.js IoT Blockchain Telemetry Dashboard
 * Reads latest verified temperature and reading count from TemperatureStorage on Ganache.
 * Note: JSON ABI booleans must be valid JavaScript lowercase `true` / `false`.
 */
const RPC_URL = process.env.REACT_APP_GANACHE_RPC || "http://127.0.0.1:7545";
const CONTRACT_ADDRESS =
  process.env.REACT_APP_CONTRACT_ADDRESS || "0xYourDeployedContractAddress";

const CONTRACT_ABI = [
  {
    inputs: [{ internalType: "int256", name: "_temperature", type: "int256" }],
    name: "storeTemperature",
    outputs: [],
    stateMutability: "nonpayable",
    type: "function",
  },
  {
    inputs: [],
    name: "getLastTemperature",
    outputs: [{ internalType: "int256", name: "", type: "int256" }],
    stateMutability: "view",
    type: "function",
  },
  {
    inputs: [],
    name: "getReadingCount",
    outputs: [{ internalType: "uint256", name: "", type: "uint256" }],
    stateMutability: "view",
    type: "function",
  },
];

function App() {
  const [temperature, setTemperature] = useState("Loading...");
  const [readingCount, setReadingCount] = useState(0);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchOnChainData = async () => {
      try {
        const web3 = new Web3(RPC_URL);
        const contract = new web3.eth.Contract(CONTRACT_ABI, CONTRACT_ADDRESS);
        const latest = await contract.methods.getLastTemperature().call();
        const count = await contract.methods.getReadingCount().call();
        setTemperature(`${latest.toString()} °C`);
        setReadingCount(Number(count));
        setError("");
      } catch (err) {
        setError("Unable to query Ganache RPC. Verify Ganache and CONTRACT_ADDRESS.");
      }
    };

    fetchOnChainData();
    const timer = setInterval(fetchOnChainData, 5000);
    return () => clearInterval(timer);
  }, []);

  return (
    <main style={{ fontFamily: "system-ui, sans-serif", maxWidth: 640, margin: "2rem auto" }}>
      <h1>IoT Blockchain Telemetry Dashboard</h1>
      <p>
        <strong>Latest Verified Temperature:</strong> {temperature}
      </p>
      <p>
        <strong>Total On-Chain Readings:</strong> {readingCount}
      </p>
      {error && <p style={{ color: "#b91c1c" }}>{error}</p>}
    </main>
  );
}

export default App;
