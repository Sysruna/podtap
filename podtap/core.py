# SPDX-License-Identifier: Apache-2.0
"""Mini-app capability validator & non-custodial checkout intent bridge."""
from __future__ import annotations
import hashlib, json, time
from typing import Any

RUNTIMES = ("workerd", "quickjs-ng", "wasmtime")
PROTOCOLS = ("ucp-v1", "ap2-v1", "x402-v2", "portone-v2")
BLOCKED = ("github.io", "gitlab.io", "pages.dev", "vercel.app", "netlify.app", "co.kr", "or.kr", "go.kr", "co.uk", "com.au")

def _unsafe(origin: str) -> bool:
    o = origin.strip().lower()
    if o in ("*", "http://*", "https://*"): return True
    if o.startswith("*."):
        suf = o[2:].split("/", 1)[0]
        return suf in BLOCKED or suf.count(".") == 0
    return False

class PodTapEngine:
    def __init__(self) -> None:
        self._apps: dict[str, dict[str, Any]] = {}

    def validate_miniapp(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        aid, rt, origs = str(payload.get("app_id") or "").strip(), str(payload.get("runtime") or "quickjs-ng"), payload.get("allowed_origins") or []
        if not aid: return 400, {"error": "app_id_required", "detail": "app_id required"}
        if rt not in RUNTIMES: return 400, {"error": "unsupported_runtime", "detail": f"invalid runtime: {rt}"}
        if not isinstance(origs, list): return 400, {"error": "invalid_origins", "detail": "allowed_origins must be a list"}
        bad = [str(o) for o in origs if _unsafe(str(o))]
        if bad: return 422, {"error": "unsafe_wildcard_origin", "detail": f"Blocked origins: {', '.join(bad)}"}
        return 200, {"valid": True, "app_id": aid, "runtime": rt, "defaultDenyEgress": True, "allowedOrigins": [str(o) for o in origs], "permissions": dict(payload.get("permissions") or {})}

    def register_miniapp(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        st, d = self.validate_miniapp(payload)
        if st >= 400: return st, d
        self._apps[d["app_id"]] = d
        return 200, {"ok": True, "miniapp": d, "count": len(self._apps)}

    def checkout_intent(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        if str(payload.get("custody") or "none").lower() != "none":
            return 403, {"error": "custodial_settlement_prohibited", "detail": "Only custody='none' direct-merchant settlement is permitted."}
        proto, mid, cur = str(payload.get("protocol") or "ucp-v1"), str(payload.get("merchant_id") or "").strip(), str(payload.get("currency") or "KRW").upper()
        try: amt = float(payload["amount"])
        except (KeyError, TypeError, ValueError): return 400, {"error": "invalid_amount", "detail": "numeric amount required"}
        if proto not in PROTOCOLS or not mid or amt <= 0: return 400, {"error": "invalid_checkout_intent", "detail": "valid protocol, merchant_id, positive amount required"}
        intent = {"protocol": proto, "merchantId": mid, "amount": amt, "currency": cur, "custody": "none", "requiresHitlApproval": True, "createdAtUnixMs": int(time.time() * 1000)}
        intent["jcsPayloadDigest"] = "sha256:" + hashlib.sha256(json.dumps(intent, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        return 200, {"ok": True, "intent": intent}
