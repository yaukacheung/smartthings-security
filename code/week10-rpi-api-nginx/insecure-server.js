// Week 10 Lab Baseline: INTENTIONALLY VULNERABLE SERVER (LOCAL LAB USE ONLY)
// Audit and remediate: Open CORS, Stack-Trace Leaks, Mass Assignment, NoSQL Injection, No Rate Limit.

require('dotenv').config();
const Hapi = require('@hapi/hapi');
const mongoose = require('mongoose');
const SensorData = require('./models/SensorData');

const init = async () => {
  await mongoose.connect(process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017/rpi_lab');

  const server = Hapi.server({
    port: process.env.PORT || 3000,
    host: '127.0.0.1',
    routes: {
      // VULNERABILITY: Open wildcard CORS
      cors: { origin: ['*'] },
    },
  });

  // VULNERABILITY: Leaks detailed error messages and stack traces
  server.ext('onPreResponse', (request, h) => {
    const response = request.response;
    if (response.isBoom) {
      response.output.payload.details = response.message;
      if (response.data && response.data.stack) {
        response.output.payload.stack = response.data.stack;
      }
    }
    return h.continue;
  });

  // VULNERABILITY: Mass Assignment (unvalidated payload passed directly to Mongoose)
  server.route({
    method: 'POST',
    path: '/api/sensors',
    handler: async (request, h) => {
      const saved = await new SensorData(request.payload).save();
      return h.response(saved).code(201);
    },
  });

  // VULNERABILITY: Unfiltered query object permits NoSQL operator injection
  server.route({
    method: 'POST',
    path: '/api/sensors/search',
    handler: async (request) => {
      return SensorData.find(request.payload || {});
    },
  });

  await server.start();
  console.log('Insecure baseline server running on %s', server.info.uri);
};

init().catch((err) => {
  console.error(err);
  process.exit(1);
});
