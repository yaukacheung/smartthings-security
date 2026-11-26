#!/usr/bin/env python3
"""Week 11 Starter: Signed OTA Manifest & Anti-Rollback Verifier (Python 3.9 stdlib + OpenSSL CLI).

Usage:
  python3 verify_ota_manifest.py manifest.json manifest.sig firmware.bin ota_pub.pem current_version
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_ed25519(manifest_path: Path, sig_path: Path, pubkey_path: Path) -> bool:
    proc = subprocess.run(
        [
            "openssl", "pkeyutl", "-verify",
            "-pubin", "-inkey", str(pubkey_path),
            "-rawin", "-in", str(manifest_path),
            "-sigfile", str(sig_path),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return proc.returncode == 0


def main() -> None:
    if len(sys.argv) != 6:
        print("Usage: verify_ota_manifest.py <manifest.json> <manifest.sig> <firmware.bin> <ota_pub.pem> <current_ver>")
        sys.exit(2)

    manifest_path, sig_path, fw_path, pub_path = [Path(p) for p in sys.argv[1:5]]
    current_version = int(sys.argv[5])

    if not verify_ed25519(manifest_path, sig_path, pub_path):
        print("REJECTED: Invalid Ed25519 manifest signature.")
        sys.exit(1)

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    sec_ver = int(manifest["security_version"])
    if sec_ver <= current_version:
        print(f"REJECTED: Anti-rollback violation (manifest={sec_ver} <= current={current_version}).")
        sys.exit(1)

    actual_hash = sha256_file(fw_path)
    if actual_hash.lower() != str(manifest["sha256"]).lower():
        print("REJECTED: Firmware SHA-256 mismatch (payload tampered or corrupted).")
        sys.exit(1)

    print(f"VERIFIED: Authentic OTA for {manifest.get('model', 'device')} (security_version={sec_ver}).")


if __name__ == "__main__":
    main()
