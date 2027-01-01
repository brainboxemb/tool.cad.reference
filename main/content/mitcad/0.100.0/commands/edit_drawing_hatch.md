{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_drawing_hatch",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_drawing_hatch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_drawing_hatch.json)

Section hatching per body

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_drawing_hatch.json)

## Native command JSON Schema

A section's hatching of a body or an occurrence on the sheet of a view (mitcad#3135): its angle, its spacing, or not sectioned (drawn whole, unhatched); the same in every view of the sheet. A field given as null goes back to the sheet's own; reset removes the choice. Not on a cut sheet. Its reference: model\_reference \{"command": "edit\_drawing\_hatch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_drawing_hatch" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` view ` | ` integer ` | Yes | The view by its id in the drawing (the drawing query lists them) | minimum: ` 1 ` |
| ` angle ` | ` integer \| null ` | No | The hatch lines' direction, degrees; null: the sheet's own | enum: ` [45, 135, null] ` |
| ` at ` | ` array ` of (` number `) | No | A point on the view: the body whose cut face (else edge) a click there picks: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | No | Instead of at: the body (F2.b0) |  |
| ` occurrence ` | ` string ` | No | The occurrence path that places the body (O1/O4); alone, every body it places |  |
| ` of ` | ` string ` | No | What of the body picked at at: the body (the default) or its occurrence | enum: ` ["body", "component"] ` |
| ` reset ` | ` boolean ` | No | The sheet's own hatching again: the choice removed | default: ` false ` |
| ` sectioned ` | ` boolean \| null ` | No | False: not sectioned, drawn whole; true: cut, also where its library says not; null sets it back to its default |  |
| ` spacing ` | ` number \| null ` | No | Between the hatch lines, paper mm, 0.5 to 20; null sets it back to its default |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F6.b0",
    "cmd": "edit_drawing_hatch",
    "drawing": "D1",
    "sectioned": false,
    "view": 2
  },
  {
    "angle": 135,
    "at": [
      251.5,
      118.0
    ],
    "cmd": "edit_drawing_hatch",
    "drawing": "D1",
    "spacing": 4,
    "view": 2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A section's hatching of a body or an occurrence on the sheet of a view (mitcad#3135): its angle, its spacing, or not sectioned (drawn whole, unhatched); the same in every view of the sheet. A field given as null goes back to the sheet's own; reset removes the choice. Not on a cut sheet. Its reference: model_reference {\"command\": \"edit_drawing_hatch\"}.",
  "examples": [
    {
      "body": "F6.b0",
      "cmd": "edit_drawing_hatch",
      "drawing": "D1",
      "sectioned": false,
      "view": 2
    },
    {
      "angle": 135,
      "at": [
        251.5,
        118.0
      ],
      "cmd": "edit_drawing_hatch",
      "drawing": "D1",
      "spacing": 4,
      "view": 2
    }
  ],
  "properties": {
    "angle": {
      "description": "The hatch lines' direction, degrees; null: the sheet's own",
      "enum": [
        45,
        135,
        null
      ],
      "type": [
        "integer",
        "null"
      ]
    },
    "at": {
      "description": "A point on the view: the body whose cut face (else edge) a click there picks: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "body": {
      "description": "Instead of at: the body (F2.b0)",
      "type": "string"
    },
    "cmd": {
      "const": "edit_drawing_hatch"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence path that places the body (O1/O4); alone, every body it places",
      "type": "string"
    },
    "of": {
      "description": "What of the body picked at at: the body (the default) or its occurrence",
      "enum": [
        "body",
        "component"
      ],
      "type": "string"
    },
    "reset": {
      "default": false,
      "description": "The sheet's own hatching again: the choice removed",
      "type": "boolean"
    },
    "sectioned": {
      "description": "False: not sectioned, drawn whole; true: cut, also where its library says not; null sets it back to its default",
      "type": [
        "boolean",
        "null"
      ]
    },
    "spacing": {
      "description": "Between the hatch lines, paper mm, 0.5 to 20; null sets it back to its default",
      "type": [
        "number",
        "null"
      ]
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
    "view"
  ],
  "title": "edit_drawing_hatch",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Section hatching per body

| Command | Fields | Result |
| --- | --- | --- |
| `edit_drawing_hatch` | `drawing`, `view` (a view of the sheet; it must show what is named); what: `body` and `occurrence`, or `occurrence` alone, or `at` (a sheet point on the view: the body whose cut face holds it, else whose edge is nearest) with `of` (`body` (default) or `component`: the occurrence that places the picked body); `angle`, `spacing`, `sectioned`, one or more: each given replaces the choice's, `null` gives it back to the sheet; or `reset: true` | `drawing`, `sheet`, `hatch` (the choice as kept; null after a reset or when nothing is left chosen); undo step `Edit hatching on Sheet1 of Drawing1` or `Reset hatching on Sheet1 of Drawing1` |

## Section hatching per body

| Query | Fields | Result |
| --- | --- | --- |
| `drawing_hatch` | `drawing`, `view`, `at` (a sheet point on the view) | `body` and `occurrence` found at the point as `edit_drawing_hatch` finds them, `body_choice` and `component_choice` (the sheet's choices for the body and for its occurrence, or null), `library_not_sectioned`, `sectioned` (whether the sheet's sections cut it) |

```json
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "body": "F6.b0", "sectioned": false}
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "at": [251.5, 118.0], "angle": 135, "spacing": 4}
{"cmd": "edit_drawing_hatch", "drawing": "D1", "view": 2, "body": "F4.b0", "angle": null}
{"query": "drawing_hatch", "drawing": "D1", "view": 2, "at": [251.5, 118.0]}
```

Refused in words: a spacing out of range (`the hatch spacing is 0.5 to 20
mm on the sheet`), another angle (`a hatch's angle is 45 or 135 degrees,
not 60`), `of: component` on a body in no component, what the view does
not show, a point on no body, a cut sheet.
