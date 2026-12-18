#!/usr/bin/env python3
"""Build MoKe OneStep release archives with Linux-friendly permissions."""
from __future__ import annotations

import os
from pathlib import Path
import stat
import tarfile
import zipfile

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "package" / "moke-onestep"
OUT = ROOT / "dist"
VERSION = "1.0.0"
PREFIX = "moke-onestep"
EXECUTABLES = {"moke.sh", "scripts/render-config.py"}


def iter_entries():
    yield SRC, Path(PREFIX), 0o755
    for current, dirs, files in os.walk(SRC):
        current_path = Path(current)
        dirs.sort()
        files.sort()
        rel_dir = current_path.relative_to(SRC)
        for name in dirs:
            p = current_path / name
            yield p, Path(PREFIX) / rel_dir / name, 0o755
        for name in files:
            p = current_path / name
            rel = p.relative_to(SRC)
            mode = 0o755 if rel.as_posix() in EXECUTABLES else 0o644
            yield p, Path(PREFIX) / rel, mode


def build_tar_gz(target: Path) -> None:
    with tarfile.open(target, "w:gz", compresslevel=6) as tf:
        for path, arcname, mode in iter_entries():
            info = tf.gettarinfo(str(path), arcname=arcname.as_posix())
            info.uid = 0
            info.gid = 0
            info.uname = ""
            info.gname = ""
            info.mode = mode
            if path.is_dir():
                tf.addfile(info)
            else:
                with path.open("rb") as fh:
                    tf.addfile(info, fh)


def build_zip(target: Path) -> None:
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path, arcname, mode in iter_entries():
            name = arcname.as_posix()
            if path.is_dir():
                zi = zipfile.ZipInfo(name.rstrip("/") + "/")
                zi.external_attr = ((stat.S_IFDIR | mode) & 0xFFFF) << 16
                zf.writestr(zi, b"")
            else:
                zi = zipfile.ZipInfo.from_file(path, name)
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.external_attr = ((stat.S_IFREG | mode) & 0xFFFF) << 16
                with path.open("rb") as fh:
                    zf.writestr(zi, fh.read())


def main() -> None:
    if not SRC.is_dir():
        raise SystemExit(f"missing package directory: {SRC}")
    OUT.mkdir(parents=True, exist_ok=True)
    tar_path = OUT / f"moke-onestep-v{VERSION}-linux.tar.gz"
    zip_path = OUT / f"moke-onestep-v{VERSION}-linux.zip"
    build_tar_gz(tar_path)
    build_zip(zip_path)
    print(f"created: {tar_path} ({tar_path.stat().st_size} bytes)")
    print(f"created: {zip_path} ({zip_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
