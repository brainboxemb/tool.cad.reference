{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.spun_profile",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.spun_profile.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.spun_profile.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.spun_profile.json)

## Input JSON Schema

Add the outline of a body, revolved about an axis, to the active sketch as a linked 3D curve in the sketch plane. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` SpunAxis `](#input-json-schema-type-spunaxis) | Yes | The axis to revolve about: X, Y or Z, or the id of a line of the active sketch. |  |
| ` body ` | [` BodyName `](#input-json-schema-type-bodyname) | Yes | The body to revolve. |  |


### Referenced types

#### Input JSON Schema type BodyName

` string `

A body's name.


#### Input JSON Schema type SpunAxis

` string `

The axis to revolve about: X, Y or Z (any case: the origin's axis), or the id of a line of the active sketch.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BodyName": {
      "description": "A body's name.",
      "type": "string"
    },
    "SpunAxis": {
      "description": "The axis to revolve about: X, Y or Z (any case: the origin's axis), or the id of a line of the active sketch.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add the outline of a body, revolved about an axis, to the active sketch as a linked 3D curve\nin the sketch plane. One undo step.",
  "properties": {
    "axis": {
      "$ref": "#/$defs/SpunAxis",
      "description": "The axis to revolve about: X, Y or Z, or the id of a line of the active sketch."
    },
    "body": {
      "$ref": "#/$defs/BodyName",
      "description": "The body to revolve."
    }
  },
  "required": [
    "body",
    "axis"
  ],
  "title": "SpunProfileParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.intersection\_curve\`, \`sketch.spun\_profile\` and \`sketch.isoparametric\_curve\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` link ` | ` string ` | Yes | The link's id (\`j1\`). |  |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` wires ` | ` array ` of (` string `) | Yes | The ids of the wires it made. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Structure: ` wires `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.intersection_curve`, `sketch.spun_profile` and `sketch.isoparametric_curve`\nreturn.",
  "properties": {
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves it made.",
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
      "description": "The link's id (`j1`).",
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
      "description": "The ids of the points it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of the wires it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "link",
    "curves",
    "points",
    "wires"
  ],
  "title": "SketchLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body: name, axis: a line of the active sketch (curve id) | X|Y|Z: the body's outline revolved about the axis, in the sketch plane. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spun",
  "id": "sketch.spun_profile",
  "label": "Spun Profile",
  "panel": "REFERENCE",
  "params": "body: name, axis: a line of the active sketch (curve id) | X|Y|Z: the body's outline revolved about the axis, in the sketch plane. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.spun_profile.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.spun_profile.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.spun_profile.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.spun_profile.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
