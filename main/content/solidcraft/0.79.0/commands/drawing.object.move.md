{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.object.move",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.object.move.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.object.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.object.move.json)

## Input JSON Schema

What \`drawing.object.move\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_mm ` | ` array ` of (` number `) | Yes | How far, \`\[x, y\]\` in millimetres of paper. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` objects ` | ` array ` of (` string `) | Yes | The things on the open drawing's sheets to move, by id: views, dimensions, notes (hole and hardware callouts too), balloons, feature control frames, datum features, tables, revision tags, placed symbols, images, and a view's label by its view's id with \`labels\`. |  |
| ` labels ` | ` array ` of (` string `) | No | Views whose label moves, not the view itself. | default: ` [] ` |


### Structure: ` by_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` labels `

- ` Array item ` — ` string `

### Structure: ` objects `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.object.move` takes.",
  "properties": {
    "by_mm": {
      "description": "How far, `[x, y]` in millimetres of paper.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "labels": {
      "default": [],
      "description": "Views whose label moves, not the view itself.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "objects": {
      "description": "The things on the open drawing's sheets to move, by id: views, dimensions, notes (hole and\nhardware callouts too), balloons, feature control frames, datum features, tables, revision\ntags, placed symbols, images, and a view's label by its view's id with `labels`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "objects",
    "by_mm"
  ],
  "title": "MoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.object.move\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` moved ` | ` array ` of (` string `) | Yes | What moved, by id: each one asked for, the views lined up with a moved view, and the labels asked for by their views' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` not_moved ` | ` array ` of ([` NotMoved `](#output-json-schema-type-notmoved)) | No | What stayed: a centre mark or line sits on what it marks, a sheet sketch or fill moves by its sketch, a set's line stands outside what it measures, a thing that goes with a view moved too. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` moved `

- ` Array item ` — ` string `

### Structure: ` not_moved `

- ` Array item ` — [` NotMoved `](#output-json-schema-type-notmoved)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type NotMoved

` object `

One thing \`drawing.object.move\` left where it is, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` object ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "NotMoved": {
      "description": "One thing `drawing.object.move` left where it is, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "object": {
          "type": "string"
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "object",
        "why"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.object.move` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved": {
      "description": "What moved, by id: each one asked for, the views lined up with a moved view, and the labels\nasked for by their views' ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "not_moved": {
      "description": "What stayed: a centre mark or line sits on what it marks, a sheet sketch or fill moves by its\nsketch, a set's line stands outside what it measures, a thing that goes with a view moved too.",
      "items": {
        "$ref": "#/$defs/NotMoved"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "moved"
  ],
  "title": "MoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
objects: ids of things on the open drawing's sheets: views, dimensions, notes (hole and hardware callouts are notes), balloons, feature control frames, datum features, tables, revision tags, placed symbols, images; labels?: ids of views whose label moves (the view stays); by_mm: [x, y] on paper → {moved: [ids], not_moved?: [{object, why}]}. Each moves its own place by by_mm: a view its centre (a view lined up with its parent moves along the line only, and the views lined up with it follow); what sits on a view asked for goes with it, once, and a thing asked for on a view that only followed still ends by_mm from where it was; a dimension its text, as drawing.dimension.edit's text_to_mm drags it, and a chain or a set its line across, as line_through_mm drags it; an anchored table keeps its anchor. What can't move stays and says why in not_moved: a centre mark, line or pitch circle sits on what it marks, a sheet sketch or fill moves by editing its sketch, a chain's or a set's texts sit on its members, a set's line stands outside what it measures, a note of the sheet's format stays as its template placed it. One undo step for them all, none when nothing moves; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "move",
  "id": "drawing.object.move",
  "label": "Move on Sheet",
  "panel": "",
  "params": "objects: ids of things on the open drawing's sheets: views, dimensions, notes (hole and hardware callouts are notes), balloons, feature control frames, datum features, tables, revision tags, placed symbols, images; labels?: ids of views whose label moves (the view stays); by_mm: [x, y] on paper → {moved: [ids], not_moved?: [{object, why}]}. Each moves its own place by by_mm: a view its centre (a view lined up with its parent moves along the line only, and the views lined up with it follow); what sits on a view asked for goes with it, once, and a thing asked for on a view that only followed still ends by_mm from where it was; a dimension its text, as drawing.dimension.edit's text_to_mm drags it, and a chain or a set its line across, as line_through_mm drags it; an anchored table keeps its anchor. What can't move stays and says why in not_moved: a centre mark, line or pitch circle sits on what it marks, a sheet sketch or fill moves by editing its sketch, a chain's or a set's texts sit on its members, a set's line stands outside what it measures, a note of the sheet's format stays as its template placed it. One undo step for them all, none when nothing moves; no model is evaluated.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
