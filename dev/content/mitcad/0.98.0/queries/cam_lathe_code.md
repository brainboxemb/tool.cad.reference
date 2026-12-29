{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "cam_lathe_code",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/cam_lathe_code.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/cam_lathe_code.json)

CAM: tool shapes, holders, machine tables and fixtures

## Upstream example (not replay-verified)

```json
{
  "code": "MGEHR2020-3; MGMN300-M",
  "query": "cam_lathe_code"
}
```

## Native reference text

CAM: tool shapes, holders, machine tables and fixtures

| Query | Fields | Result |
|---|---|---|
| `cam_lathe_code` | `code` | `{code}`: what the holder's or insert's code of a grooving, parting or threading tool says, or both with a semicolon between them (docs/cam.md "Standard tool libraries and tool cribs"): `{kind ("grooving", "parting", "threading"), hand, inside, size (the shank or the bar), width, nose_radius, min_bore, angle, full_profile, pitch}` in mm and degrees, what the codes do not say left out; null when it is no such code or the two do not go together. `MGEHR 2020-3`, `MGIVR 2520-3`, `SPB26-3`, `SMBB2026`, `SER 2020K16`, `SNR0016Q16`, `MGMN300`, `MRMN300`, `SP300`, `16ER AG60`, `16ER 1.5 ISO`, `16IR 14 W` are read. A parting insert's `width` is its real one (`SP200` 2.2, `SP300` 3.1, `SP400` 4.1 mm); another size and a blade alone (`SPB26-3`) give none. Turning tools' and boring bars' ISO codes are read by `insert` of `cam_tool_put` |
