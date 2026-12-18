#!/usr/bin/env python3
"""Assemble the single-file self-extracting installer `moke`.

The result is:  moke.stub  +  __MOKE_PAYLOAD_BELOW__  +  dist/moke-onestep-v1.0.0-linux.tar.gz
Run after build_release.py so the embedded payload is always the latest package.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STUB = ROOT / "moke.stub"
TARBALL = ROOT / "dist" / "moke-onestep-v1.0.0-linux.tar.gz"
OUT = ROOT / "moke"
MARKER = b"__MOKE_PAYLOAD_BELOW__\n"


def main() -> None:
    stub = STUB.read_bytes().replace(b"\r\n", b"\n")
    if not stub.endswith(b"\n"):
        stub += b"\n"
    payload = TARBALL.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    stub = stub.replace(b"__PAYLOAD_SHA256__", digest.encode("ascii"))
    if b"__PAYLOAD_SHA256__" in stub:
        raise SystemExit("stub still contains placeholder __PAYLOAD_SHA256__")
    if b"\n" + MARKER in stub:
        raise SystemExit("stub must not contain the payload marker line")
    OUT.write_bytes(stub + b"\n" + MARKER + payload)
    print(f"payload: {TARBALL.name} ({len(payload)} bytes, sha256={digest})")
    print(f"created: {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
