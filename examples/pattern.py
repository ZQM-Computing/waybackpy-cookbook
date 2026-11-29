#!/usr/bin/env python3
"""Convert a Wayback Machine timestamp into an ISO capture time.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"timestamp":"20260102030405","original":"https://example.test/page","statuscode":"200"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    ts = data["timestamp"]
    captured = f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}T{ts[8:10]}:{ts[10:12]}:{ts[12:14]}Z"
    return {"captured_at": captured, "url": data.get("original", ""), "status": int(data.get("statuscode", 0))}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
