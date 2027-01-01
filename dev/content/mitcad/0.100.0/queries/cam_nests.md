{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_nests",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_nests.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_nests.json)

Nest Parts

## Native reference text

Nest Parts

| Query | Fields | Result |
|---|---|---|
| `cam_nests` | | `{nests}`: each nest as kept (below) with `setups`: per sheet `{sheet, setup, setup_name}` (`setup` null when its setup was deleted), `lengths` (worked out, mm: `{stocks, spacing, edge, thickness}`, a stock as `[width, height]`, null for an offcut and for what cannot be worked out) and `out_of_date` (why its layout is out of date, in words; [below](#a-nests-lengths)) |

### Nest Parts > A nest's lengths

Nothing moves by itself: `out_of_date` in `cam_nests`, and in the `nest` of
its sheets' setups in `cam_setups` when there is a reason, says `A length the
components were nested with has changed.`, `A length of the nest cannot be worked
out any more.` or `A component has another size than when it was nested.`
`nest_parts` with the `nest` alone lays it out again. The layout keeps the
lengths it was worked out with (`lengths`) only when one is an expression.
