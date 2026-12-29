{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "add_inspection_balloons",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/add_inspection_balloons.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/add_inspection_balloons.json)

Inspection balloons, fiducials and inspection tables

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/add_inspection_balloons.json)

## Native command JSON Schema

Inspection Balloon (mitcad#6963): numbers dimensions and other annotations on any of the drawing's sheets for an inspection report, each with its item number in a hexagon on a short leader; the numbers run on over the whole drawing in the order given. An annotation that has one keeps it. One undo step. Result: drawing, balloons (annotation, item, of, sheet). Its reference: model\_reference \{"command": "add\_inspection\_balloons"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotations ` | ` array ` of (` integer `) | Yes | The dimensions and annotations by their annotation ids, in the order to number them | minItems: ` 1 ` |
| ` cmd ` | ` "add_inspection_balloons" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Structure: ` annotations `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "annotations": [
      3,
      4,
      7
    ],
    "cmd": "add_inspection_balloons",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Inspection Balloon (mitcad#6963): numbers dimensions and other annotations on any of the drawing's sheets for an inspection report, each with its item number in a hexagon on a short leader; the numbers run on over the whole drawing in the order given. An annotation that has one keeps it. One undo step. Result: drawing, balloons (annotation, item, of, sheet). Its reference: model_reference {\"command\": \"add_inspection_balloons\"}.",
  "examples": [
    {
      "annotations": [
        3,
        4,
        7
      ],
      "cmd": "add_inspection_balloons",
      "drawing": "D1"
    }
  ],
  "properties": {
    "annotations": {
      "description": "The dimensions and annotations by their annotation ids, in the order to number them",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "minItems": 1,
      "type": "array"
    },
    "cmd": {
      "const": "add_inspection_balloons"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "annotations"
  ],
  "title": "add_inspection_balloons",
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
| `add_inspection_balloons` | `drawing`, `annotations` (ids, on any of the drawing's sheets) | `drawing`, `balloons` (each `annotation`, `item`, `of`, `sheet`): a balloon beside each annotation on its own sheet, numbered on in the order given. One that has a balloon keeps it; refused when all of them have. One undo step |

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
