{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.group.properties",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.group.properties.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.group.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.group.properties.json)

## Input JSON Schema

Change a group and capture its shape again from where its curves are now: its scale, its name and its members. The constraints wholly inside the new members are held, except those that drove while the group existed. Whether the constraints it holds are drawn can be changed on its own, without capturing its shape again.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` string ` | Yes | The group's id. |  |
| ` add ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Curves to add to the group, by id. |  |
| ` name ` | ` string \| null ` | No | The group's new name; empty text removes it. Default: as it is. | default: ` null ` |
| ` remove ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | Members to take out of the group, by id. |  |
| ` scale ` | [` GroupScale `](#input-json-schema-type-groupscale) \| ` null ` | No | fixed or free. Default: as it is. |  |
| ` show_constraints ` | ` boolean \| null ` | No | Draw the constraints and dimensions the group holds while it is closed (true) or hide them (false). Default: as it is. Given alone, it changes nothing else, and an open group takes it too. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch: its feature id or name. Default: the one being edited. |  |


### Structure: ` add `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` remove `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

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
  "description": "Change a group and capture its shape again from where its curves are now: its scale, its\nname and its members. The constraints wholly inside the new members are held, except those\nthat drove while the group existed. Whether the constraints it holds are drawn can be changed\non its own, without capturing its shape again.",
  "properties": {
    "add": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Curves to add to the group, by id."
    },
    "group": {
      "description": "The group's id.",
      "type": "string"
    },
    "name": {
      "default": null,
      "description": "The group's new name; empty text removes it. Default: as it is.",
      "type": [
        "string",
        "null"
      ]
    },
    "remove": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Members to take out of the group, by id."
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
      "description": "fixed or free. Default: as it is."
    },
    "show_constraints": {
      "default": null,
      "description": "Draw the constraints and dimensions the group holds while it is closed (true) or hide\nthem (false). Default: as it is. Given alone, it changes nothing else, and an open group\ntakes it too.",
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
    "group"
  ],
  "title": "GroupPropertiesParams",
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
group: id; scale?: fixed|free; name? (empty removes it); add?: [curve ids]; remove?: [member ids]; show_constraints?: bool (draw the constraints and dimensions the group holds while it is closed, faded; default as it is, and hidden on a new group). Captures the group's shape again from where its curves are now; held constraints no longer inside it are released as Ungroup releases them (`dropped` lists those removed). Refused while the group is open (sketch.group.open), except show_constraints given alone, which changes nothing else. Returns as sketch.group.make; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.properties",
  "label": "Group Properties",
  "panel": "",
  "params": "group: id; scale?: fixed|free; name? (empty removes it); add?: [curve ids]; remove?: [member ids]; show_constraints?: bool (draw the constraints and dimensions the group holds while it is closed, faded; default as it is, and hidden on a new group). Captures the group's shape again from where its curves are now; held constraints no longer inside it are released as Ungroup releases them (`dropped` lists those removed). Refused while the group is open (sketch.group.open), except show_constraints given alone, which changes nothing else. Returns as sketch.group.make; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
