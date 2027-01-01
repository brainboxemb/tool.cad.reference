{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.open",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.open.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.open.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.open.json)

**Typed schema status:** Input — Available; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Open one of the design's drawings.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes | Its id (\`drawing.list\`), or a name only one drawing has. |  |
| ` reply ` | [` DrawingReplyKind `](#input-json-schema-type-drawingreplykind) | No | What to return: \`full\`, as \`drawing.inspect\`, or \`short\`, the drawing's id and name and each sheet's id, name and view count. Default: full. |  |


### Referenced types

#### Input JSON Schema type DrawingReplyKind

` "full" ` \| ` "short" `

How creating or opening a drawing replies.

- ` oneOf 1 ` — ` "full" `: The whole drawing inspection.
- ` oneOf 2 ` — ` "short" `: The drawing and sheet identities, with view counts.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingReplyKind": {
      "description": "How creating or opening a drawing replies.",
      "oneOf": [
        {
          "const": "full",
          "description": "The whole drawing inspection.",
          "type": "string"
        },
        {
          "const": "short",
          "description": "The drawing and sheet identities, with view counts.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open one of the design's drawings.",
  "properties": {
    "drawing": {
      "description": "Its id (`drawing.list`), or a name only one drawing has.",
      "type": "string"
    },
    "reply": {
      "$ref": "#/$defs/DrawingReplyKind",
      "description": "What to return: `full`, as `drawing.inspect`, or `short`, the drawing's id and name and\neach sheet's id, name and view count. Default: full."
    }
  },
  "required": [
    "drawing"
  ],
  "title": "DrawingOpenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
drawing: id (from drawing.list) or name (one only one drawing has); reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]}). The drawing commands then change it; the model's wait until drawing.close
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.open",
  "label": "Open Drawing",
  "panel": "",
  "params": "drawing: id (from drawing.list) or name (one only one drawing has); reply?: full (default, as drawing.inspect) or short ({id, name, sheets: [{id, name, views (count)}]}). The drawing commands then change it; the model's wait until drawing.close",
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
| 0.73.0 | metadata changed | input: introduced |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
