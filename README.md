![podtap banner](assets/banner.svg)

# podtap

Mini-app capability manifest validator (workerd/quickjs-ng/wasmtime) and non-custodial checkout intent bridge (UCP/AP2/x402/PortOne V2) with MCP 2026-07-28.

- **License**: Apache-2.0 (Python standard library only, zero runtime dependencies)
- **Standalone Default Port**: `:8805`
- **Contracts**: Draft 2020-12 `v0.2.2` (`schemas/contracts/contracts.lock.json`)
- **Protocols**: HTTP/1.1, RFC 9457 `application/problem+json`, Stateless MCP `2026-07-28`

## Quickstart (Standalone)
```bash
python3 -m podtap.cli serve --host 127.0.0.1 --port 8805
curl -fsS http://127.0.0.1:8805/health
curl -fsS http://127.0.0.1:8805/.well-known/sysruna-service.json
```

## EreOn MSA Integration
Configure `PODTAP_URL=http://labs-podtap:8805` and `EREON_LABS_REGISTRY=1` on `Sysruna/ereon`.

## Verification
```bash
python3 tools/verify_contracts.py
python3 tools/verify_license_zones.py
python3 -m unittest discover -s tests -v
```

- Portal: https://www.sysruna.com/oss/podtap
