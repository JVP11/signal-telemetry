![SIGNAL — REAL-TIME TELEMETRY STREAM](assets/header.svg)

# SIGNAL

A local WebSocket server that publishes simulated altitude and battery telemetry at roughly 5 Hz. Each connection has its own elapsed-time counter.

**Stack:** Python / WebSockets · **Stage:** Educational prototype · **Origin:** AI-assisted engineering lab

## Architecture

```text
Synthetic generator → WebSocket → client
```

## Quick start

```bash
git clone https://github.com/JVP11/signal-telemetry.git
cd signal-telemetry
```

```bash
python -m pip install -r requirements.txt
python signal_server.py
```

## Expected behavior

Connect a WebSocket client to ws://127.0.0.1:8765. Messages are JSON with simulated, elapsed_s, altitude_m and battery_percent fields.

## Constraints & validation

All values are synthetic. Localhost only. No hardware connection, authentication or persistence. See the verification section for automated checks; full runtime validation is not recorded. Header graphics illustrate concepts, not measured outputs.

## Verification

[![Verify](https://github.com/JVP11/signal-telemetry/actions/workflows/verify.yml/badge.svg)](https://github.com/JVP11/signal-telemetry/actions/workflows/verify.yml)

Local WebSocket integration test using synthetic telemetry.

Run locally: `python -m unittest discover -v`.

## Live dashboard

Start `python signal_server.py`, then open `dashboard.html` locally and click Connect. The browser displays rolling altitude and battery plots, JSON packets and packet-arrival intervals; it retries dropped connections every two seconds until disconnected. Arrival intervals are not end-to-end network latency. All data remains simulated.

## Next steps

Add measured performance and an independently reviewed demonstration before claiming production readiness.

---

[JVP / Engineering portfolio](https://github.com/JVP11)

## Stream benchmark

Run `python benchmark.py --count 50` to measure local packet receive rate, median and maximum inter-arrival interval. No end-to-end latency or network throughput claim is made.
