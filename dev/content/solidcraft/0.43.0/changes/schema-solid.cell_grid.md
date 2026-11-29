{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "solid.cell_grid — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-solid.cell_grid.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/solid.cell_grid.md)

[Current command](../commands/solid.cell_grid.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /properties/keepout_clip ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/CellClipParam"}, {"type": "null"}], "description": "What happens to cells a keep-out's edge crosses (a loop inside the field). Default: the\nsame as `clip`, so one mode serves every loop."} `` |
| ` /properties/margin ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The least clearance from a cell to every edge of the field and its keep-outs, with\n`clip: whole`. Default 0: a cell may touch an edge."} `` |
| ` /properties/snap_inset ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/snap_inset `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/NumberExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `clip: snap`, how many lattice lines further in each straight field edge moves after\nit snaps: a whole number, default 0. The edge cells become whole cells and the rim a\nwhole number of grid rows thicker. Keep-outs are not moved."
}
```

Native metadata comparison only; runtime compatibility is not verified.
