{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.repair_link",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.repair_link.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.repair_link.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.repair_link.json)

## Input JSON Schema

Point a link of the sketch being edited at a new source. Its curves and points keep their ids, and the constraints on them, where the new geometry has the same shape.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` link ` | [` RepairLinkId `](#input-json-schema-type-repairlinkid) | Yes | The link to repair. |  |
| ` ref ` | ` not specified ` | Yes | The new source, as one entry of \`sketch.project\`'s \`refs\` takes it (\`\{edge: \[x,y,z\], body?, path?\}\`, \`\{face: …\}\`, \`\{vertex: …\}\`, \`\{body\}\`, \`\{sketch, curve\}\`, …); \`path\` names the exact occurrence placement by occurrence ids. |  |
| ` body ` | ` string \| null ` | No | The body whose placement a pick is read in (read by the engine's frame mapping, before the command runs). Usually given inside \`ref\` instead. | default: ` null ` |


### Referenced types

#### Input JSON Schema type RepairLinkId

` string `

The id of the link to repair.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RepairLinkId": {
      "description": "The id of the link to repair.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Point a link of the sketch being edited at a new source. Its curves and points keep their\nids, and the constraints on them, where the new geometry has the same shape.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body whose placement a pick is read in (read by the engine's frame mapping, before\nthe command runs). Usually given inside `ref` instead.",
      "type": [
        "string",
        "null"
      ]
    },
    "link": {
      "$ref": "#/$defs/RepairLinkId",
      "description": "The link to repair."
    },
    "ref": {
      "description": "The new source, as one entry of `sketch.project`'s `refs` takes it (`{edge: [x,y,z],\nbody?, path?}`, `{face: …}`, `{vertex: …}`, `{body}`, `{sketch, curve}`, …); `path` names\nthe exact occurrence placement by occurrence ids."
    }
  },
  "required": [
    "link",
    "ref"
  ],
  "title": "RepairLinkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.repair\_link\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | Its curves' ids now. |  |
| ` dropped_constraints ` | ` array ` of (` string `) | Yes | The constraints removed with geometry the new source doesn't have. |  |
| ` link ` | ` string ` | Yes | The link's id. |  |
| ` points ` | ` array ` of (` string `) | Yes | Its points' ids now. |  |
| ` rebuilt ` | ` boolean ` | Yes | The new geometry has another shape, so the link's curves were made again. |  |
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

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` dropped_constraints `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.repair_link` returns.",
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
    "curves": {
      "description": "Its curves' ids now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dropped_constraints": {
      "description": "The constraints removed with geometry the new source doesn't have.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "link": {
      "description": "The link's id.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "Its points' ids now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rebuilt": {
      "description": "The new geometry has another shape, so the link's curves were made again.",
      "type": "boolean"
    }
  },
  "required": [
    "link",
    "rebuilt",
    "dropped_constraints",
    "curves",
    "points"
  ],
  "title": "RepairLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
link: id; ref: a reference as sketch.project takes it (with path?: [occurrence ids]). The link reads the new source; its curves and points keep their ids, and the constraints on them, where the new geometry has the same shape
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "project",
  "id": "sketch.repair_link",
  "label": "Repair Link",
  "panel": "",
  "params": "link: id; ref: a reference as sketch.project takes it (with path?: [occurrence ids]). The link reads the new source; its curves and points keep their ids, and the constraints on them, where the new geometry has the same shape",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.repair_link.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.repair_link.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.repair_link.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.repair_link.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.repair_link.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.repair_link.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
