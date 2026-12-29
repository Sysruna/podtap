# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import argparse
import os

from podtap.http_base import run_server
from podtap.server import create_handler


def main() -> int:
    parser = argparse.ArgumentParser(prog="podtap")
    sub = parser.add_subparsers(dest="cmd")
    sp = sub.add_parser("serve")
    sp.add_argument("--host", default=os.environ.get("PODTAP_HOST", "127.0.0.1"))
    sp.add_argument("--port", type=int, default=int(os.environ.get("PODTAP_PORT", "8805")))
    args = parser.parse_args()
    if args.cmd in (None, "serve"):
        host = getattr(args, "host", "127.0.0.1")
        port = getattr(args, "port", 8805)
        print(f"podtap v0.2.2 listening on http://{host}:{port}", flush=True)
        run_server(host, port, create_handler())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
