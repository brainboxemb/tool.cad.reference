{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "nest_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/nest_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/nest_cut_sheet.json)

Sheet process profiles \> Cut sheets: kerf compensation and nesting

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/nest_cut_sheet.json)

## Native command JSON Schema

Places every part of a cut sheet by simple automatic nesting: each turned so its longer side lies along the sheet's width, in rows from the lower left corner, the tallest first (mitcad#1939). Result: drawing, warnings. Its reference: model\_reference \{"command": "nest\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "nest_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` gap ` | ` number ` | No | The room between parts and from the edges, mm; 5 when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "nest_cut_sheet",
    "drawing": "D1",
    "gap": 5
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places every part of a cut sheet by simple automatic nesting: each turned so its longer side lies along the sheet's width, in rows from the lower left corner, the tallest first (mitcad#1939). Result: drawing, warnings. Its reference: model_reference {\"command\": \"nest_cut_sheet\"}.",
  "examples": [
    {
      "cmd": "nest_cut_sheet",
      "drawing": "D1",
      "gap": 5
    }
  ],
  "properties": {
    "cmd": {
      "const": "nest_cut_sheet"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "gap": {
      "description": "The room between parts and from the edges, mm; 5 when left out",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "nest_cut_sheet",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

### Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each loop flattened, its
edges moved along their normals, corners mitred, a mitre longer than four
times the offset bevelled), so the beam leaves each part at its size.

```json
{"cmd":"nest_cut_sheet","drawing":"CutSheet1","gap":5}
```

`nest_cut_sheet` (and `add_cut_sheet` with `"nest": true`) places every
part by simple automatic nesting (`cut_sheet::nest`): each turned so that
its longer side lies along the sheet's width when it fits so, then in rows
from the sheet's lower left corner, the tallest first, `gap` (default 5 mm)
apart and from the edges. Parts that do not fit on the sheet are warned
about as before. One undo step, "Nest the parts of CutSheet1".
