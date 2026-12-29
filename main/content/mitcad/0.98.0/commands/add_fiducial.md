{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "add_fiducial",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/add_fiducial.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/add_fiducial.json)

Inspection balloons, fiducials and inspection tables

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/add_fiducial.json)

## Native command JSON Schema

Fiducial (mitcad#6963): an inspection item's number in a triangle, placed freely on a sheet or on a view it then moves with; the inspection table's Fiducial column gives its sheet and zone, the one the sheet's frame marks there (ISO 5457 on A sizes and custom sizes, ASME Y14.1 on ANSI sizes; without zones by the same rule). One undo step. Result: drawing, annotation. Its reference: model\_reference \{"command": "add\_fiducial"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Its middle: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "add_fiducial" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` item ` | ` integer ` | Yes | The inspection item by its number | minimum: ` 1 ` |
| ` sheet ` | ` integer ` | No | The sheet by its index | default: ` 0 `; minimum: ` 0 ` |
| ` view ` | ` integer ` | No | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      120,
      180
    ],
    "cmd": "add_fiducial",
    "drawing": "D1",
    "item": 2,
    "sheet": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fiducial (mitcad#6963): an inspection item's number in a triangle, placed freely on a sheet or on a view it then moves with; the inspection table's Fiducial column gives its sheet and zone, the one the sheet's frame marks there (ISO 5457 on A sizes and custom sizes, ASME Y14.1 on ANSI sizes; without zones by the same rule). One undo step. Result: drawing, annotation. Its reference: model_reference {\"command\": \"add_fiducial\"}.",
  "examples": [
    {
      "at": [
        120,
        180
      ],
      "cmd": "add_fiducial",
      "drawing": "D1",
      "item": 2,
      "sheet": 1
    }
  ],
  "properties": {
    "at": {
      "description": "Its middle: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "add_fiducial"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "item": {
      "description": "The inspection item by its number",
      "minimum": 1,
      "type": "integer"
    },
    "sheet": {
      "default": 0,
      "description": "The sheet by its index",
      "minimum": 0,
      "type": "integer"
    },
    "view": {
      "description": "The view by its id in the drawing (the drawing query lists them)",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "item",
    "at"
  ],
  "title": "add_fiducial",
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

Inspection balloons, fiducials and inspection tables

| Command | Fields | Result |
|---|---|---|
| `add_fiducial` | `drawing`, `sheet` (0), `item` (an inspection item's number), `at`, `view` (optional: the view it moves with) | `drawing`, `annotation` |

## Inspection balloons, fiducials and inspection tables

```json
{"cmd": "add_inspection_balloons", "drawing": "D1", "annotations": [1, 2, 3, 4]}
{"cmd": "add_inspection_table", "drawing": "D1", "sheet": 1, "at": [30, 280], "own_columns": ["Gauge"]}
{"cmd": "add_fiducial", "drawing": "D1", "sheet": 0, "item": 2, "at": [85, 220], "view": 1}
{"cmd": "renumber_inspection_balloons", "drawing": "D1"}
```

**What is numbered.** A dimension or any other annotation of a view or of
what is drawn on the sheet, a text, a table; not a line, an arc, a hatch or
another inspection item, and none that is hidden or broken. An annotation
has one balloon at most.

**A fiducial** is the number in a triangle, with no datum behind it.
`add_fiducial` with a `view` keeps its place from the view's.
