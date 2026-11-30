{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "edit_cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/edit_cut_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/edit_cut_sheet.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/edit_cut_sheet.json)

## Native command JSON Schema

Renames a cut sheet and changes its material's size. Its reference: model\_reference \{"command": "edit\_cut\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_cut_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` height ` | ` number ` | No | The material's height, mm |  |
| ` kerf ` | ` number ` | No | The cutting beam's width, mm (0 to 10; 0: none) |  |
| ` name ` | ` string ` | No | Its new name |  |
| ` width ` | ` number ` | No | The material's width, mm |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_cut_sheet",
    "drawing": "D1",
    "width": 1220
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a cut sheet and changes its material's size. Its reference: model_reference {\"command\": \"edit_cut_sheet\"}.",
  "examples": [
    {
      "cmd": "edit_cut_sheet",
      "drawing": "D1",
      "width": 1220
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_cut_sheet"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "height": {
      "description": "The material's height, mm",
      "type": "number"
    },
    "kerf": {
      "description": "The cutting beam's width, mm (0 to 10; 0: none)",
      "type": "number"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    },
    "width": {
      "description": "The material's width, mm",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "edit_cut_sheet",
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

Cut sheets

| Command | Fields | Result |
|---|---|---|
| `edit_cut_sheet` | `drawing`, `name`, `width`, `height` | undo step `Rename CutSheet1` or `Edit CutSheet1` |

### Sheet process profiles > Cut sheets: kerf compensation and nesting

`add_cut_sheet` and `edit_cut_sheet` take `kerf` (mm, 0 to 10; 0 or left
out: none); the `drawing` query of a cut sheet gives it. `export_cut_sheet`
moves each loop's path half the kerf away from the material, outer loops
out and holes in (`cut_sheet::kerf_compensated`: each loop flattened, its
edges moved along their normals, corners mitred, a mitre longer than four
times the offset bevelled), so the beam leaves each part at its size.
