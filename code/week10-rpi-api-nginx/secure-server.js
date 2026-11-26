// Week 10 Starter: Hardened Raspberry Pi Hapi.js 21.x + Mongoose API Server
// Controls: Joi validation, explicit field allowlisting, strict CORS, rate limiting, generic 500 errors.

require('dotenv').config();
const Hapi = require('@hapi/hapi');
const Boom = require('@hapi/boom');
const Joi = require('joi');
const mongoose = require('mongoose');
const SensorData = require('./models/SensorData');

const ALLOWED_ORIGINS = (process.env.ALLOWED_ORIGINS || 'https://hub.example.local').split(',');

const sensorPayloadSchema = Joi.object({
  deviceId: Joi.string().alphanum().min(3).max(32).required(),
  temperature: Joi.number().min(-50).max(150).required(),
  humidity: Joi.number().min(0).max(100).required(),
}).unknown(false);

const init = async () => {
  await mongoose.connect(process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017/rpi_lab');

  const server = Hapi.server({
    port: process.env.PORT || 3001,
    host: '127.0.0.1',
    routes: {
      cors: {
        origin: ALLOWED_ORIGINS,
        headers: ['Accept', 'Content-Type', 'Authorization'],
        maxAge: 60,
        credentials: true,
      },
    },
  });

  // Per-IP sliding-window rate limiter (100 requests / minute)
  const rateLimitMap = new Map();
  server.ext('onRequest', (request, h) => {
    const ip = request.info.remoteAddress;
    const now = Date.now();
    const recent = (rateLimitMap.get(ip) || []).filter((ts) => now - ts < 60000);
    if (recent.length >= 100) {
      throw Boom.tooManyRequests('Rate limit exceeded');
    }
    recent.push(now);
    rateLimitMap.set(ip, recent);
    return h.continue;
  });

  // Generic HTTP 500 error responses (log details server-side only)
  server.ext('onPreResponse', (request, h) => {
    const response = request.response;
    if (response.isBoom && response.output.statusCode >= 500) {
      console.error('Internal Server Error:', response.message);
      response.output.payload = {
        statusCode: 500,
        error: 'Internal Server Error',
        message: 'An unexpected error occurred',
      };
    }
    return h.continue;
  });

  server.route({
    method: 'POST',
    path: '/api/sensors',
    options: { validate: { payload: sensorPayloadSchema } },
    handler: async (request, h) => {
      // Explicit field allowlisting prevents Mass Assignment
      const { deviceId, temperature, humidity } = request.payload;
      const saved = await new SensorData({ deviceId, temperature, humidity }).save();
      return h.response(saved).code(201);
    },
  });

  server.route({
    method: 'GET',
    path: '/api/sensors',
    options: {
      validate: {
        query: Joi.object({
          deviceId: Joi.string().alphanum().min(3).max(32).optional(),
          limit: Joi.number().integer().min(1).max(100).default(25),
        }).unknown(false),
      },
    },
    handler: async (request) => {
      const filter = request.query.deviceId ? { deviceId: String(request.query.deviceId) } : {};
      return SensorData.find(filter).sort({ createdAt: -1 }).limit(request.query.limit).lean();
    },
  });

  await server.start();
  console.log('Hardened RPi API server running on %s', server.info.uri);
};

init().catch((err) => {
  console.error(err);
  process.exit(1);
});
