{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.group.close",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.group.close.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.group.close.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.group.close.json)

## Input JSON Schema

Close the group open for editing its contents: its new shape is captured into the same group, relative to its axis, which did not move. The curves drawn while it was open join it, and the constraints wholly inside it are held again.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` string \| null ` | No | The group's id. Default: the sketch's open group. | default: ` null ` |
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
  "description": "Close the group open for editing its contents: its new shape is captured into the same\ngroup, relative to its axis, which did not move. The curves drawn while it was open join it,\nand the constraints wholly inside it are held again.",
  "properties": {
    "group": {
      "default": null,
      "description": "The group's id. Default: the sketch's open group.",
      "type": [
        "string",
        "null"
      ]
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
  "title": "GroupCloseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.group.close\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` added ` | ` array ` of (` string `) | Yes | The ids of the curves drawn while it was open that became members. |  |
| ` dof ` | ` integer ` | Yes | The sketch's degrees of freedom after the command. | minimum: ` 0 `; format: ` "uint" ` |
| ` group ` | ` string ` | Yes | The group's id. |  |
| ` held ` | ` array ` of (` string `) | Yes | The ids of the constraints the group holds now. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` array ` of (` string `) | No | The ids of the curves drawn while it was open that cannot be members (projected curves, offset outputs, patterns spanning outside the group, text on a path outside the group, curves of another group): they stay outside it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` removed ` | ` boolean ` | No | The group had no curve left, and went with its axis. |  |


### Structure: ` added `

- ` Array item ` — ` string `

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

### Structure: ` held `

- ` Array item ` — ` string `

### Structure: ` left_out `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.group.close` returns.",
  "properties": {
    "added": {
      "description": "The ids of the curves drawn while it was open that became members.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
    "dof": {
      "description": "The sketch's degrees of freedom after the command.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The group's id.",
      "type": "string"
    },
    "held": {
      "description": "The ids of the constraints the group holds now.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "left_out": {
      "description": "The ids of the curves drawn while it was open that cannot be members (projected curves,\noffset outputs, patterns spanning outside the group, text on a path outside the group,\ncurves of another group): they stay outside it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed": {
      "description": "The group had no curve left, and went with its axis.",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "group",
    "held",
    "added",
    "dof",
    "sketch"
  ],
  "title": "GroupCloseResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group?: id (default the sketch's open group). Captures the open group's new shape into the same group, relative to its axis, which did not move: the curves drawn while it was open join it (`added`; projected curves, offset outputs, patterns spanning outside the group and text on a path outside the group stay outside: `left_out`), and the constraints wholly inside it are held again. Constraints from outside onto its axis or its points stay as they are. A group left with no curve goes with its axis (`removed`). Returns group, held, added, left_out?, removed?, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.close",
  "label": "Close Group",
  "panel": "",
  "params": "group?: id (default the sketch's open group). Captures the open group's new shape into the same group, relative to its axis, which did not move: the curves drawn while it was open join it (`added`; projected curves, offset outputs, patterns spanning outside the group and text on a path outside the group stay outside: `left_out`), and the constraints wholly inside it are held again. Constraints from outside onto its axis or its points stay as they are. A group left with no curve goes with its axis (`removed`). Returns group, held, added, left_out?, removed?, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
