# -*- coding: utf-8 -*-
"""Build a single-file Windows NSIS installer for ReadPage (朗页).

Usage (from repository root):
    python scripts/build.py                       # build win-unpacked via electron-builder, then NSIS
    python scripts/build.py --unpacked-dir DIR    # repack app.asar onto an existing win-unpacked folder

Requires: npm dependencies installed (electron, electron-builder), and makensis (NSIS 3).
Set MAKENSIS=/path/to/makensis.exe if makensis is not on PATH.
"""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD_DIR = ROOT / "build"
STAGING = BUILD_DIR / "staging" / "win-unpacked"
OUT_DIR = BUILD_DIR / "release"
OUT_EXE = OUT_DIR / "ReadPage-Setup-1.0.0.exe"


def find_makensis() -> str:
    candidates = []
    if os.environ.get("MAKENSIS"):
        candidates.append(Path(os.environ["MAKENSIS"]))
    on_path = shutil.which("makensis")
    if on_path:
        candidates.append(Path(on_path))
    local_app = os.environ.get("LOCALAPPDATA")
    if local_app:
        cache = Path(local_app) / "electron-builder" / "Cache" / "nsis"
        if cache.is_dir():
            candidates.extend(sorted(cache.glob("*/Bin/makensis.exe"), reverse=True))
            candidates.extend(sorted(cache.glob("nsis-*/Bin/makensis.exe"), reverse=True))
    for c in candidates:
        if c.is_file():
            return str(c)
    raise SystemExit("makensis not found. Install NSIS 3 or set the MAKENSIS environment variable.")


def run(cmd):
    print("+", " ".join(str(x) for x in cmd), flush=True)
    subprocess.run([str(x) for x in cmd], check=True, cwd=str(ROOT))


def prepare_staging(unpacked_dir: str | None, asar_js: str | None):
    if STAGING.parent.exists():
        shutil.rmtree(STAGING.parent)
    STAGING.parent.mkdir(parents=True, exist_ok=True)

    if unpacked_dir:
        src = Path(unpacked_dir).resolve()
        if not src.is_dir():
            raise SystemExit(f"--unpacked-dir does not exist: {src}")
        print(f"Copying runtime from {src} ...")
        shutil.copytree(src, STAGING)
        boot_log = STAGING / "_boot.log"
        if boot_log.exists():
            boot_log.unlink()
        # Repack application code so app.asar matches this repository exactly.
        app_stage = BUILD_DIR / "app-stage"
        if app_stage.exists():
            shutil.rmtree(app_stage)
        app_stage.mkdir(parents=True)
        for name in ("main.js", "page.html", "package.json", "LICENSE"):
            shutil.copy2(ROOT / name, app_stage / name)
        asar_pkg = Path(asar_js).resolve() if asar_js else ROOT / "node_modules" / "@electron" / "asar" / "bin" / "asar.js"
        if asar_pkg.is_file():
            run(["node", asar_pkg, "pack", app_stage, STAGING / "resources" / "app.asar"])
        else:
            run(["npx", "--no-install", "asar", "pack", app_stage, STAGING / "resources" / "app.asar"])
    else:
        run(["npx", "--no-install", "electron-builder", "--win", "dir"])
        produced = BUILD_DIR / "dist" / "win-unpacked"
        if not produced.is_dir():
            raise SystemExit(f"electron-builder did not produce {produced}")
        shutil.copytree(produced, STAGING)
        boot_log = STAGING / "_boot.log"
        if boot_log.exists():
            boot_log.unlink()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--unpacked-dir", help="Existing win-unpacked runtime directory")
    parser.add_argument("--asar-js", help="Optional path to @electron/asar bin/asar.js")
    args = parser.parse_args()

    prepare_staging(args.unpacked_dir, args.asar_js)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if OUT_EXE.exists():
        OUT_EXE.unlink()

    makensis = find_makensis()
    nsi = ROOT / "installer" / "readpage.nsi"
    cmd = [
        makensis,
        "/INPUTCHARSET",
        "UTF8",
        f"/DSTAGING_DIR={STAGING}",
        f"/DOUT_FILE={OUT_EXE}",
        f"/DICON_FILE={ROOT / 'buildRes' / 'icon.ico'}",
        nsi,
    ]
    run(cmd)

    digest = hashlib.sha256(OUT_EXE.read_bytes()).hexdigest().upper()
    size = OUT_EXE.stat().st_size
    print(f"\nBuilt: {OUT_EXE}")
    print(f"Size:  {size} bytes ({size / 1024 / 1024:.2f} MiB)")
    print(f"SHA256: {digest}")


if __name__ == "__main__":
    main()
