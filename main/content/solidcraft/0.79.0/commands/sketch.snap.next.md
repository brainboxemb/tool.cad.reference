{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.snap.next",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.snap.next.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.snap.next.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.snap.next.json)

## Input JSON Schema

\`sketch.snap.next\`, \`sketch.snap.previous\` and \`sketch.snap.hold\` take no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`sketch.snap.next`, `sketch.snap.previous` and `sketch.snap.hold` take no parameters.",
  "title": "SnapStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.snap.next\`, \`sketch.snap.previous\` and \`sketch.snap.hold\` return. The window moves the snap of the point being placed \`step\` places along what lies near the cursor; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` step ` | ` integer ` | Yes | 1: the next element, further from the cursor; -1: the one before; 0: the one it is on. | minimum: ` -128 `; maximum: ` 127 `; format: ` "int8" ` |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.snap.next`, `sketch.snap.previous` and `sketch.snap.hold` return. The window moves the snap of the\npoint being placed `step` places along what lies near the cursor; the design is not changed\nand nothing is added to undo.",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "step": {
      "description": "1: the next element, further from the cursor; -1: the one before; 0: the one it is on.",
      "format": "int8",
      "maximum": 127,
      "minimum": -128,
      "type": "integer"
    }
  },
  "required": [
    "step"
  ],
  "title": "SnapStep",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → step: 1; while a sketch tool places a point, the window holds its snap on the next curve, crossing, midpoint or point, going outwards from the cursor and round to the nearest again; the click places the point there. Never edits the design
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "snap",
  "id": "sketch.snap.next",
  "label": "Next Snap",
  "panel": "",
  "params": "no parameters → step: 1; while a sketch tool places a point, the window holds its snap on the next curve, crossing, midpoint or point, going outwards from the cursor and round to the nearest again; the click places the point there. Never edits the design",
  "ribbon": [],
  "shortcut": "CloseBracket",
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
| 0.79.0 (current) | unchanged | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
