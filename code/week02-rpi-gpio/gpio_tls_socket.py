#!/usr/bin/env python3
"""Week 2 Starter: TLS-wrapped Python sensor client/server socket for Raspberry Pi.

Generate local test certificates first:
  openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 \
    -keyout server.key -out server.crt -days 365 -nodes -subj "/CN=localhost"
"""

import json
import socket
import ssl
import sys
from datetime import datetime, timezone


def run_server(host: str = "127.0.0.1", port: int = 8443) -> None:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile="server.crt", keyfile="server.key")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as raw_sock:
        raw_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        raw_sock.bind((host, port))
        raw_sock.listen(5)
        print(f"TLS sensor server listening on {host}:{port}")
        with context.wrap_socket(raw_sock, server_side=True) as tls_sock:
            conn, addr = tls_sock.accept()
            with conn:
                data = conn.recv(4096).decode("utf-8")
                print(f"Received encrypted payload from {addr}: {data}")
                conn.sendall(b'{"status":"ok"}\n')


def run_client(host: str = "127.0.0.1", port: int = 8443) -> None:
    context = ssl.create_default_context(cafile="server.crt")
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    payload = json.dumps({
        "device_id": "rpi-sensor-01",
        "temp_c": 22.8,
        "ts": datetime.now(timezone.utc).isoformat(),
    }).encode("utf-8")

    with socket.create_connection((host, port)) as raw_sock:
        with context.wrap_socket(raw_sock, server_hostname="localhost") as tls_sock:
            tls_sock.sendall(payload)
            reply = tls_sock.recv(1024).decode("utf-8")
            print(f"Server reply over {tls_sock.version()}: {reply.strip()}")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "client"
    if mode == "server":
        run_server()
    else:
        run_client()
