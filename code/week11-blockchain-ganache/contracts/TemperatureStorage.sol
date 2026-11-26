// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title TemperatureStorage
 * @notice Hardened IoT temperature telemetry contract for Ganache / Truffle labs.
 * Enforces writer authorization (onlyAuthorizedSensor), physical range checks,
 * timestamped history, and indexed audit events.
 */
contract TemperatureStorage {
    address public owner;
    address public authorizedSensor;
    int256 private lastTemperature;

    struct Reading {
        int256 temperature;
        uint256 timestamp;
        address reporter;
    }

    Reading[] private history;

    event TemperatureRecorded(int256 temperature, uint256 timestamp, address indexed reporter);
    event SensorAuthorized(address indexed newSensor);

    modifier onlyOwner() {
        require(msg.sender == owner, "Caller is not contract owner");
        _;
    }

    modifier onlyAuthorizedSensor() {
        require(
            msg.sender == authorizedSensor || msg.sender == owner,
            "Caller is not an authorized IoT sensor"
        );
        _;
    }

    constructor(address _sensorAddress) {
        owner = msg.sender;
        authorizedSensor = _sensorAddress;
    }

    function setAuthorizedSensor(address _newSensor) external onlyOwner {
        require(_newSensor != address(0), "Invalid zero address");
        authorizedSensor = _newSensor;
        emit SensorAuthorized(_newSensor);
    }

    function storeTemperature(int256 _temperature) external onlyAuthorizedSensor {
        require(_temperature >= -50 && _temperature <= 150, "Temperature out of physical bounds");
        lastTemperature = _temperature;
        history.push(Reading(_temperature, block.timestamp, msg.sender));
        emit TemperatureRecorded(_temperature, block.timestamp, msg.sender);
    }

    function getLastTemperature() external view returns (int256) {
        return lastTemperature;
    }

    function getReadingCount() external view returns (uint256) {
        return history.length;
    }

    function getReadingAt(uint256 index) external view returns (int256, uint256, address) {
        require(index < history.length, "Reading index out of bounds");
        Reading storage r = history[index];
        return (r.temperature, r.timestamp, r.reporter);
    }
}
