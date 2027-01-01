{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.group.ungroup",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.group.ungroup.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.group.ungroup.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.group.ungroup.json)

## Input JSON Schema

Turn a group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again, a free group's dimensions that are plain numbers first scaled to its size; the others are removed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` string ` | Yes | The group's id. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or name. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turn a group back into plain geometry, its axis staying as a plain construction line. Its\nheld constraints that hold where the geometry is now drive again, a free group's dimensions\nthat are plain numbers first scaled to its size; the others are removed.",
  "properties": {
    "group": {
      "description": "The group's id.",
      "type": "string"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch: its feature id or name. Default: the one being edited."
    }
  },
  "required": [
    "group"
  ],
  "title": "UngroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.group.ungroup\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves that were the group's members. |  |
| ` dropped ` | ` array ` of (` string `) | Yes | The ids of the held constraints that did not hold where the geometry is now (a turned group's horizontals, a resized group's dimensions driven by parameters), and were removed. |  |
| ` restored ` | ` array ` of (` string `) | Yes | The ids of the held constraints that drive again: they hold where the geometry is now. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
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

### Structure: ` dropped `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` restored `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.group.ungroup` returns.",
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
      "description": "The ids of the curves that were the group's members.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dropped": {
      "description": "The ids of the held constraints that did not hold where the geometry is now (a turned\ngroup's horizontals, a resized group's dimensions driven by parameters), and were removed.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "restored": {
      "description": "The ids of the held constraints that drive again: they hold where the geometry is now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "restored",
    "dropped",
    "sketch"
  ],
  "title": "UngroupResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id. Turns the group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again (a free group's dimensions that are plain numbers scale with it first); the others (a turned group's horizontals, a resized group's dimensions driven by parameters) are removed. Returns curves (the former members), restored and dropped (constraint ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.ungroup",
  "label": "Ungroup",
  "panel": "",
  "params": "group: id. Turns the group back into plain geometry, its axis staying as a plain construction line. Its held constraints that hold where the geometry is now drive again (a free group's dimensions that are plain numbers scale with it first); the others (a turned group's horizontals, a resized group's dimensions driven by parameters) are removed. Returns curves (the former members), restored and dropped (constraint ids); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
