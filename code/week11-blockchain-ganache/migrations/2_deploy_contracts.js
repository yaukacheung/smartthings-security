const TemperatureStorage = artifacts.require("TemperatureStorage");

module.exports = function (deployer, _network, accounts) {
  // Authorize Ganache account[0] as the Raspberry Pi sensor publisher
  const sensorAccount = accounts[0];
  deployer.deploy(TemperatureStorage, sensorAccount);
};
