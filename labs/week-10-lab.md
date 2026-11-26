# Week 10 Lab: Hardening an RPi Hapi/Express API and NGINX Proxy

**Aligned Reading:** [Chapter 8](../../chapters/08-smart-home-hubs-and-mobile-companions.md)  
**Companion Slides:** [Week 10 Lab Deck (PPTX)](week-10-lab.pptx)

## Learning Objectives

- Audit an insecure Raspberry Pi sensor API (Hapi.js/Express + MongoDB/Mongoose) for NoSQL injection, Mass Assignment, Reflected/Stored XSS, open CORS, and stack-trace leakage.
- Remediate the API using **Joi** / `express-validator`, **Helmet.js**, **JWT** authentication middleware, strict CORS allowlists, generic error handling, and per-IP rate limiting.
- Deploy an **NGINX** TLS reverse proxy with security headers, `limit_except GET POST`, and automated RPi `/heartbeat` availability monitoring.

## Environment & Prerequisites

- Raspberry Pi or Linux VM with Node.js (v20+), MongoDB, NGINX, Python 3 (`requests`), and `curl` or Postman.

## Lab Tasks

### Task 1: Baseline Insecure RPi API Audit

1. Inspect an unvalidated Hapi.js/Express server (`new SensorData(request.payload)`, `origin: ['*']`, raw Boom/Express error stacks, no rate limit).
2. Test how an unvalidated `POST /api/sensors` accepts arbitrary extra fields (Mass Assignment) and how unfiltered query objects permit NoSQL operator injection (`{"$ne": ""}`).

### Task 2: Harden the RPi API Server

1. Add **Joi** (Hapi.js) or `express-validator` (Express.js) schemas restricting `deviceId`, `temperature`, and `humidity` types and ranges.
2. Enforce JWT bearer authentication (`dotenv` secret), strict HTTPS CORS origins, Helmet.js headers, per-IP rate limiting (100 req/min), and generic HTTP `500` responses.

### Task 3: NGINX TLS Reverse Proxy & RPi `/heartbeat`

1. Configure NGINX to redirect port `80` -> `443` (`301`), set `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, and `X-Frame-Options: SAMEORIGIN`, apply `limit_except GET POST { deny all; }`, and proxy to `http://localhost:3001`.
2. Add `location /heartbeat { return 200 'OK\n'; }`, run a Python `requests` heartbeat probe from your Raspberry Pi, and verify the logged `200` entry in `/var/log/nginx/access.log`.

## Verification Checklist

- Malformed payloads, NoSQL operators, and unauthenticated requests return HTTP `400`/`401`/`403`.
- NGINX enforces HTTPS, security headers, method restrictions, and logs RPi `/heartbeat` probes cleanly.
