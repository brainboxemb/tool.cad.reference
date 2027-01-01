{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.group.make",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.group.make.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.group.make.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.group.make.json)

## Input JSON Schema

Make a group of sketch curves: they keep their shape relative to each other while the group moves and turns as one (and scales, with scale free). A construction line, the group's axis, is added: its start is the group origin. Coincident on the origin places the group; parallel, perpendicular or an angle on the axis turns it. Nothing moves. The constraints wholly inside the curves are held: kept, not solved, until the group is ungrouped.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` NameList `](#input-json-schema-type-namelist) | Yes | The curves of the group, by id; a member spline brings its guide lines, and any curve of a text or sketch pattern brings the whole text or pattern. Refused: curves already in a group, projected curves, text on a path without its path and offset outputs. |  |
| ` name ` | ` string \| null ` | No | The group's name, at most 200 characters. Default: none (it is named by its id). | default: ` null ` |
| ` origin ` | ` string \| null ` | No | A point the group origin goes on, by id: a member point, or another point, which the origin is then made coincident with. Default: the centre of the curves' bounding box. The axis runs along sketch +X for half the box's diagonal, rounded to 1, 2 or 5 times a power of ten. | default: ` null ` |
| ` scale ` | [` GroupScale `](#input-json-schema-type-groupscale) \| ` null ` | No | fixed (default) or free. |  |
| ` show_constraints ` | ` boolean \| null ` | No | Draw the constraints and dimensions the group holds while it is closed. Default: false (they are hidden: the group shows its curves, axis and glyph). | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or name. Default: the one being edited. |  |


### Structure: ` scale `

- ` anyOf 1 ` — [` GroupScale `](#input-json-schema-type-groupscale)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type GroupScale

` string `

fixed: the group keeps its size (3 degrees of freedom); free: it keeps its proportions, and one length dimension sets its size (4 degrees of freedom). enum: ` ["fixed", "free"] `


#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "GroupScale": {
      "description": "fixed: the group keeps its size (3 degrees of freedom); free: it keeps its proportions, and one length dimension sets its size (4 degrees of freedom).",
      "enum": [
        "fixed",
        "free"
      ],
      "type": "string"
    },
    "NameList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names (at most 10000)."
    },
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
  "description": "Make a group of sketch curves: they keep their shape relative to each other while the group\nmoves and turns as one (and scales, with scale free). A construction line, the group's axis,\nis added: its start is the group origin. Coincident on the origin places the group; parallel,\nperpendicular or an angle on the axis turns it. Nothing moves. The constraints wholly inside\nthe curves are held: kept, not solved, until the group is ungrouped.",
  "properties": {
    "curves": {
      "$ref": "#/$defs/NameList",
      "description": "The curves of the group, by id; a member spline brings its guide lines, and any curve of a\ntext or sketch pattern brings the whole text or pattern. Refused: curves already in a\ngroup, projected curves, text on a path without its path and offset outputs."
    },
    "name": {
      "default": null,
      "description": "The group's name, at most 200 characters. Default: none (it is named by its id).",
      "type": [
        "string",
        "null"
      ]
    },
    "origin": {
      "default": null,
      "description": "A point the group origin goes on, by id: a member point, or another point, which the\norigin is then made coincident with. Default: the centre of the curves' bounding box. The\naxis runs along sketch +X for half the box's diagonal, rounded to 1, 2 or 5 times a power\nof ten.",
      "type": [
        "string",
        "null"
      ]
    },
    "scale": {
      "anyOf": [
        {
          "$ref": "#/$defs/GroupScale"
        },
        {
          "type": "null"
        }
      ],
      "description": "fixed (default) or free."
    },
    "show_constraints": {
      "default": null,
      "description": "Draw the constraints and dimensions the group holds while it is closed. Default: false\n(they are hidden: the group shows its curves, axis and glyph).",
      "type": [
        "boolean",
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
  "required": [
    "curves"
  ],
  "title": "GroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.group.make\` and \`sketch.group.properties\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` string ` | Yes | The id of the group's axis line. |  |
| ` dof ` | ` integer ` | Yes | The sketch's degrees of freedom after the command. | minimum: ` 0 `; format: ` "uint" ` |
| ` group ` | ` string ` | Yes | The group's id. |  |
| ` held ` | ` array ` of (` string `) | Yes | The ids of the constraints the group holds (kept, not solved). |  |
| ` origin ` | ` string ` | Yes | The id of the group origin, the axis's start point. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` dropped ` | ` array ` of (` string `) | No | \`sketch.group.properties\`: the ids of the constraints it no longer holds that did not hold where the geometry is, and were removed. |  |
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

### Structure: ` held `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.group.make` and `sketch.group.properties` return.",
  "properties": {
    "axis": {
      "description": "The id of the group's axis line.",
      "type": "string"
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
    "dropped": {
      "description": "`sketch.group.properties`: the ids of the constraints it no longer holds that did not hold\nwhere the geometry is, and were removed.",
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
      "description": "The group's id.",
      "type": "string"
    },
    "held": {
      "description": "The ids of the constraints the group holds (kept, not solved).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "origin": {
      "description": "The id of the group origin, the axis's start point.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
    "axis",
    "origin",
    "held",
    "dof",
    "sketch"
  ],
  "title": "GroupResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves: [ids] (from the selection: its curves, and a selected point as the origin; naming any curve of a text or sketch pattern includes the whole text or pattern); scale?: fixed|free (default fixed: the group keeps its size, 3 degrees of freedom; free: its proportions, one length dimension sets its size, 4); origin?: point id the group origin goes on (default the curves' bounding-box centre); name? (at most 200 characters); show_constraints?: bool (default false: while the group is closed, the constraints and dimensions it holds are hidden). The curves keep their shape relative to each other and move as one; a construction line is added as the group's axis, from its origin along sketch +X: place the group with a coincident on the origin and turn it with parallel or an angle on the axis. Nothing moves. The constraints wholly inside the curves are held (kept, not solved) until Ungroup. Refused: curves in another group, projected curves, text on a path without its path, offset outputs. Returns group, axis, origin, held, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.make",
  "label": "Make Group",
  "panel": "MODIFY",
  "params": "curves: [ids] (from the selection: its curves, and a selected point as the origin; naming any curve of a text or sketch pattern includes the whole text or pattern); scale?: fixed|free (default fixed: the group keeps its size, 3 degrees of freedom; free: its proportions, one length dimension sets its size, 4); origin?: point id the group origin goes on (default the curves' bounding-box centre); name? (at most 200 characters); show_constraints?: bool (default false: while the group is closed, the constraints and dimensions it holds are hidden). The curves keep their shape relative to each other and move as one; a construction line is added as the group's axis, from its origin along sketch +X: place the group with a coincident on the origin and turn it with parallel or an angle on the axis. Nothing moves. The constraints wholly inside the curves are held (kept, not solved) until Ungroup. Refused: curves in another group, projected curves, text on a path without its path, offset outputs. Returns group, axis, origin, held, dof; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Make Group",
      "tab": "Sketch"
    },
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "Make Group",
      "tab": "Sketch"
    }
  ],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
