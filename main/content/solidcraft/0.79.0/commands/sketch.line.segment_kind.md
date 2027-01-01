{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.line.segment_kind",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.line.segment_kind.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.line.segment_kind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.line.segment_kind.json)

## Input JSON Schema

Switch the window's Line tool between lines and arcs, until switched again, while its chain is being drawn and its option for arcs by pointer direction is on. Changes nothing in the design; to draw such an arc in a call, use \`sketch.arc.tangent\` with \`direction\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SegmentKind `](#input-json-schema-type-segmentkind) \| ` null ` | No | What to draw from here on. Default: the other of the two. | default: ` null ` |


### Structure: ` kind `

- ` anyOf 1 ` — [` SegmentKind `](#input-json-schema-type-segmentkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SegmentKind

` "line" ` \| ` "arc" `

What the Line tool draws with each click.

- ` oneOf 1 ` — ` "line" `: A straight line.
- ` oneOf 2 ` — ` "arc" `: An arc, by the way the pointer leaves the chain's last point.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SegmentKind": {
      "description": "What the Line tool draws with each click.",
      "oneOf": [
        {
          "const": "line",
          "description": "A straight line.",
          "type": "string"
        },
        {
          "const": "arc",
          "description": "An arc, by the way the pointer leaves the chain's last point.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Switch the window's Line tool between lines and arcs, until switched again, while its chain\nis being drawn and its option for arcs by pointer direction is on. Changes nothing in the\ndesign; to draw such an arc in a call, use `sketch.arc.tangent` with `direction`.",
  "properties": {
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/SegmentKind"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "What to draw from here on. Default: the other of the two."
    }
  },
  "title": "SegmentKindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.line.segment\_kind\` returns. The window switches its Line tool; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` kind ` | [` SegmentKind `](#output-json-schema-type-segmentkind) \| ` null ` | No | What was asked for; left out when the call asked for the other of the two. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` switched ` | ` boolean \| null ` | No | Whether the window's Line tool switched; left out where there is no window. False when the tool draws that already, or when there is nothing to switch (the status line says why). |  |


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

### Structure: ` kind `

- ` anyOf 1 ` — [` SegmentKind `](#output-json-schema-type-segmentkind)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SegmentKind

` "line" ` \| ` "arc" `

What the Line tool draws with each click.

- ` oneOf 1 ` — ` "line" `: A straight line.
- ` oneOf 2 ` — ` "arc" `: An arc, by the way the pointer leaves the chain's last point.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "SegmentKind": {
      "description": "What the Line tool draws with each click.",
      "oneOf": [
        {
          "const": "line",
          "description": "A straight line.",
          "type": "string"
        },
        {
          "const": "arc",
          "description": "An arc, by the way the pointer leaves the chain's last point.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.line.segment_kind` returns. The window switches its Line tool; the design is not\nchanged and nothing is added to undo.",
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
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/SegmentKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "What was asked for; left out when the call asked for the other of the two."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "switched": {
      "description": "Whether the window's Line tool switched; left out where there is no window. False when the\ntool draws that already, or when there is nothing to switch (the status line says why).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "SegmentKindResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
kind?: line | arc (default: the other of the two) → kind?, switched? (whether the window's Line tool switched): while the window's Line tool draws a chain with its option for arcs by pointer direction on, it draws that from here on, until switched again or the chain ends; a new chain starts with lines. Never edits the design: to draw such an arc, sketch.arc.tangent with direction
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc_tangent",
  "id": "sketch.line.segment_kind",
  "label": "Switch Line and Arc",
  "panel": "",
  "params": "kind?: line | arc (default: the other of the two) → kind?, switched? (whether the window's Line tool switched): while the window's Line tool draws a chain with its option for arcs by pointer direction on, it draws that from here on, until switched again or the chain ends; a new chain starts with lines. Never edits the design: to draw such an arc, sketch.arc.tangent with direction",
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
| 0.76.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
