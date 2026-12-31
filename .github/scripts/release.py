#!/usr/bin/env python3
"""Runs the release script that finish-app ships, with this repo's settings."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "finish-app/scripts"))
import release

release.BASE = (1, 1, -1)    # makes 1.1.0, the version in the manifests, the first release
release.main()
