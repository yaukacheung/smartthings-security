const mongoose = require('mongoose');

const sensorDataSchema = new mongoose.Schema(
  {
    deviceId: { type: String, required: true, trim: true },
    temperature: { type: Number, required: true },
    humidity: { type: Number, required: true },
    timestamp: { type: Date, default: Date.now },
  },
  {
    timestamps: true,
    collection: 'sensors',
  }
);

module.exports = mongoose.model('SensorData', sensorDataSchema);
