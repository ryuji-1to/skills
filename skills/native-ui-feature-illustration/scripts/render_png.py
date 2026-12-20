#!/usr/bin/env python3
"""Render a self-contained local SVG or HTML artboard to an exact-size PNG."""

import argparse
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path


def find_browser(explicit):
    if explicit:
        return explicit
    candidates = (
        "google-chrome",
        "google-chrome-stable",
        "chromium",
        "chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    )
    for candidate in candidates:
        if executable := shutil.which(candidate):
            return executable
    raise SystemExit("Chrome or Chromium was not found. Supply --browser with its executable path.")


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def png_size(path):
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise SystemExit(f"Invalid PNG: {path}")
    return struct.unpack(">II", header[16:24])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Local SVG or HTML file containing the artboard")
    parser.add_argument("output", type=Path, help="PNG destination")
    parser.add_argument("--width", type=positive_int, default=900, help="CSS viewport width")
    parser.add_argument("--height", type=positive_int, default=600, help="CSS viewport height")
    parser.add_argument("--scale", type=positive_int, default=2, help="Device pixel ratio")
    parser.add_argument("--browser", help="Chrome/Chromium executable path")
    parser.add_argument("--overwrite", action="store_true", help="Replace the destination if it already exists")
    args = parser.parse_args()

    source = args.source.resolve()
    output = args.output.resolve()
    if not source.is_file():
        raise SystemExit(f"Source file not found: {source}")
    if output.exists() and not args.overwrite:
        raise SystemExit(f"Output already exists: {output}. Choose a new filename or pass --overwrite.")
    output.parent.mkdir(parents=True, exist_ok=True)
    browser = find_browser(args.browser)

    with tempfile.TemporaryDirectory(prefix="ui-illustration-") as profile:
        temporary_png = Path(profile) / "illustration.png"
        command = [
            browser,
            "--headless",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-first-run",
            "--disable-background-networking",
            "--disable-extensions",
            f"--user-data-dir={profile}",
            f"--force-device-scale-factor={args.scale}",
            f"--window-size={args.width},{args.height}",
            f"--screenshot={temporary_png}",
            source.as_uri(),
        ]
        subprocess.run(command, check=True, timeout=60, capture_output=True)
        width, height = png_size(temporary_png)
        expected = (args.width * args.scale, args.height * args.scale)
        if (width, height) != expected:
            raise SystemExit(f"Expected {expected[0]} × {expected[1]} pixels; got {width} × {height}.")
        shutil.copyfile(temporary_png, output)
    print(f"Rendered {output} ({width} × {height} pixels)")


if __name__ == "__main__":
    main()
