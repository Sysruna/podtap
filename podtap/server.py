# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations
from typing import Any
from podtap.core import PodTapEngine
from podtap.http_base import make_handler, problem_json

TOOLS = [
    {"name": "podtap_validate_miniapp", "description": "Validate mini-app runtime & origin permissions.", "inputSchema": {"type": "object", "required": ["app_id"]}},
    {"name": "podtap_register_miniapp", "description": "Register isolated mini-app manifest.", "inputSchema": {"type": "object", "required": ["app_id"]}},
    {"name": "podtap_checkout_intent", "description": "Emit non-custodial checkout intent (custody=none).", "inputSchema": {"type": "object", "required": ["merchant_id", "amount"]}},
]

def create_handler():
    eng = PodTapEngine()
    def call_tool(name: str, args: dict[str, Any]):
        m = {"podtap_validate_miniapp": eng.validate_miniapp, "podtap_register_miniapp": eng.register_miniapp, "podtap_checkout_intent": eng.checkout_intent}
        return m[name](args) if name in m else (404, {"error": "unknown_tool", "detail": name})
    def route(method: str, path: str, body: dict[str, Any], tid: str):
        m = {("POST", "/v1/miniapps/validate"): eng.validate_miniapp, ("POST", "/v1/miniapps/register"): eng.register_miniapp, ("POST", "/v1/checkout/intent"): eng.checkout_intent}
        if (method, path) in m:
            st, d = m[(method, path)](body)
            return (st, problem_json(st, d["error"], "Error", d["detail"], path, tid), True) if st >= 400 else (st, d, False)
        return None
    return make_handler(TOOLS, call_tool, route)
