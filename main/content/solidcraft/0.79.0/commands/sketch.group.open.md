{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.group.open",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.group.open.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.group.open.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.group.open.json)

## Input JSON Schema

Open a group to edit its contents in place, without ungrouping it: it stays where it is (its axis, and everything outside it, is held where it is while it is open), the constraints it holds drive again, and its curves can be changed with every sketch tool. Curves drawn while it is open join it when it closes. Another open group is closed first.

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
  "description": "Open a group to edit its contents in place, without ungrouping it: it stays where it is (its\naxis, and everything outside it, is held where it is while it is open), the constraints it\nholds drive again, and its curves can be changed with every sketch tool. Curves drawn while\nit is open join it when it closes. Another open group is closed first.",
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
  "title": "GroupOpenParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.group.open\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dropped ` | ` array ` of (` string `) | Yes | The ids of the constraints it held that did not hold where the geometry is (a turned group's horizontals, a resized group's dimensions driven by parameters), and were removed. |  |
| ` group ` | ` string ` | Yes | The id of the group now open. |  |
| ` restored ` | ` array ` of (` string `) | Yes | The ids of the constraints it held that drive again. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` closed ` | ` string \| null ` | No | The id of the group that was open before and was closed first. |  |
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
  "description": "What `sketch.group.open` returns.",
  "properties": {
    "closed": {
      "description": "The id of the group that was open before and was closed first.",
      "type": [
        "string",
        "null"
      ]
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
    "dropped": {
      "description": "The ids of the constraints it held that did not hold where the geometry is (a turned\ngroup's horizontals, a resized group's dimensions driven by parameters), and were removed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The id of the group now open.",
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
      "description": "The ids of the constraints it held that drive again.",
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
    "group",
    "restored",
    "dropped",
    "sketch"
  ],
  "title": "GroupOpenResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id. Opens the group to edit its curves in place, without ungrouping it: the group stays where it is (its axis, and everything outside the group, is held where it is while it is open), the constraints it held drive again (those that no longer hold where the geometry is, as after a turn or a resize, are removed: `dropped`), and its curves can be trimmed, filleted, dimensioned, dragged one by one, deleted, and drawn to. One group is open at a time: another open group is closed first (`closed`). Finishing the sketch closes it. Returns group, restored, dropped, closed?; sketch?: id or name (default: the sketch being edited). A group stays open only while its sketch is edited, so `sketch` must be the sketch being edited: edit that sketch first
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.open",
  "label": "Edit Group Contents",
  "panel": "",
  "params": "group: id. Opens the group to edit its curves in place, without ungrouping it: the group stays where it is (its axis, and everything outside the group, is held where it is while it is open), the constraints it held drive again (those that no longer hold where the geometry is, as after a turn or a resize, are removed: `dropped`), and its curves can be trimmed, filleted, dimensioned, dragged one by one, deleted, and drawn to. One group is open at a time: another open group is closed first (`closed`). Finishing the sketch closes it. Returns group, restored, dropped, closed?; sketch?: id or name (default: the sketch being edited). A group stays open only while its sketch is edited, so `sketch` must be the sketch being edited: edit that sketch first",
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
