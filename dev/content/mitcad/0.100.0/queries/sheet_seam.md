{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_seam",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_seam.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_seam.json)

Queries \> sheet\_seam

## Native reference text

### sheet_seam

```json
{"query": "sheet_seam","body":"F3.b0","stationary":{"feature":"F3","slot":0},"moving":{"feature":"F3","slot":1}}
```

The two boundaries of the registered seam two panels of a sheet body share (a
coplanar seam a Bend can fold), the `stationary` panel's first. No such seam,
or several, fail. It is an MCP read-only query.


#### Sheet-metal bodies > The sheet-metal command UI

The Sheet Metal commands, the browser's Sheet Metal folder and the Flat
Pattern export use [`sheet_reference`](#sheet_reference),
[`sheet_seam`](#sheet_seam), [`sheet_corner_edges`](#sheet_corner_edges) and
[`sheet_bodies`](#sheet_bodies), and a Face may bring rules of its own
([`sheet_face`](#sheet_face)). The application's side:
[app/COMMANDS.md](../../../../app/COMMANDS-2.md#sheet-metal).

### Queries > sheet_reference

- On a sheet a feature took away (`invalid`), a pick that cannot be answered
  is refused with that feature and why (`this body is no longer sheet metal:
  Extrude1 changed it …`), not as a wall that is not its own; so are
  `sheet_seam` and `sheet_flange_corners`.
