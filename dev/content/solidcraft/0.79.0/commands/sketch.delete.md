{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.delete.json)

## Input JSON Schema

Delete curves, points and constraints (dimensions too) from a sketch, by id; a sketch's wires and linked geometry too. The sketch origin cannot be deleted. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` SketchEntityIds `](#input-json-schema-type-sketchentityids) | Yes | What to delete: curve, point, constraint, wire, link or group ids. A group's id, or its axis line, ungroups the group (its curves stay); deleting a group's last member deletes the group and its axis. |  |
| ` preserve_projection_link ` | ` boolean ` | No | Keep identifiable surviving projection edges linked. Default: false, break the remaining link; but true when the delete takes the last piece cut from a projected edge, so the link stays for its other edges. | default: ` false ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchEntityIds

` array ` of (` string `) \| ` string `

Ids, as a list of text (at least one, at most 10000) or a single id.

- ` anyOf 1 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchEntityIds": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "type": "string"
        }
      ],
      "description": "Ids, as a list of text (at least one, at most 10000) or a single id."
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
  "description": "Delete curves, points and constraints (dimensions too) from a sketch, by id; a sketch's\nwires and linked geometry too. The sketch origin cannot be deleted. One undo step.",
  "properties": {
    "entities": {
      "$ref": "#/$defs/SketchEntityIds",
      "description": "What to delete: curve, point, constraint, wire, link or group ids. A group's id, or its\naxis line, ungroups the group (its curves stay); deleting a group's last member deletes\nthe group and its axis."
    },
    "preserve_projection_link": {
      "default": false,
      "description": "Keep identifiable surviving projection edges linked. Default: false, break the remaining\nlink; but true when the delete takes the last piece cut from a projected edge, so the link\nstays for its other edges.",
      "type": "boolean"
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
      "description": "The sketch. Default: the one being edited."
    }
  },
  "required": [
    "entities"
  ],
  "title": "DeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes | How many ids were given (all of them were found). | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve; null when it was not solved again. |  |
| ` broken_links ` | ` array ` of ([` BrokenLink `](#output-json-schema-type-brokenlink)) | No | Projections part of which was deleted and whose deleted members could not be recorded: what remained of each is normal geometry now. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` released_patterns ` | ` array ` of (` string `) | No | The ids of the sketch patterns the delete released: the copies left are ordinary geometry now, and no longer follow the pattern's quantity or spacing. Left out when there is none. |  |


### Structure: ` broken_links `

- ` Array item ` — [` BrokenLink `](#output-json-schema-type-brokenlink)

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

### Structure: ` released_patterns `

- ` Array item ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type BrokenLink

` object `

A projection \`sketch.delete\` broke off.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` link ` | ` string ` | Yes | The projection's id. |  |
| ` why ` | ` string ` | Yes | Why its deleted members could not be recorded. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchSolve

` object `

The sketch's solve after an edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left, a sketch's drawn 3D curves' included (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the constraints solved, keeping the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planar_dof ` | ` integer \| null ` | No | For a sketch with drawn 3D curves, or with infinite lines whose points slide along them: the planar sketch's own degrees of freedom, each such point's slide counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` wires_solved ` | ` boolean \| null ` | No | For a sketch with drawn 3D curves: whether its 3D constraints hold. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BrokenLink": {
      "description": "A projection `sketch.delete` broke off.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "link": {
          "description": "The projection's id.",
          "type": "string"
        },
        "why": {
          "description": "Why its deleted members could not be recorded.",
          "type": "string"
        }
      },
      "required": [
        "link",
        "why"
      ],
      "type": "object"
    },
    "SketchSolve": {
      "description": "The sketch's solve after an edit.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "planar_dof": {
          "description": "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843).",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "solved": {
          "description": "Whether the constraints solved, keeping the sketch's orientation.",
          "type": "boolean"
        },
        "wires_solved": {
          "description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.delete` returns.",
  "properties": {
    "broken_links": {
      "description": "Projections part of which was deleted and whose deleted members could not be recorded:\nwhat remained of each is normal geometry now.",
      "items": {
        "$ref": "#/$defs/BrokenLink"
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
    "deleted": {
      "description": "How many ids were given (all of them were found).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "released_patterns": {
      "description": "The ids of the sketch patterns the delete released: the copies left are ordinary geometry\nnow, and no longer follow the pattern's quantity or spacing. Left out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchSolve"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve; null when it was not solved again."
    }
  },
  "required": [
    "deleted",
    "sketch"
  ],
  "title": "DeleteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [curve, point, constraint, group, 3D curve or link ids] (a link's id deletes its curves and points; a group's id or its axis line ungroups the group; its last member takes the group and its axis with it; every member of the group open for Edit Group Contents closes it first, so the curves drawn in it go too); preserve_projection_link?: bool (default false: break what remains of a partially deleted projection or text into normal geometry; but true when the delete takes the last piece cut from a projected edge: that edge's hidden source goes too, and the link stays for its other edges). With true, leave deleted source edges out and keep the rest linked where identifiable; otherwise break it off (listed in `broken_links` with why). Deleting part of a sketch pattern releases it: the copies left stay as ordinary geometry (listed in `released_patterns`); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "delete",
  "id": "sketch.delete",
  "label": "Delete Sketch Entities",
  "panel": "",
  "params": "entities: [curve, point, constraint, group, 3D curve or link ids] (a link's id deletes its curves and points; a group's id or its axis line ungroups the group; its last member takes the group and its axis with it; every member of the group open for Edit Group Contents closes it first, so the curves drawn in it go too); preserve_projection_link?: bool (default false: break what remains of a partially deleted projection or text into normal geometry; but true when the delete takes the last piece cut from a projected edge: that edge's hidden source goes too, and the link stays for its other edges). With true, leave deleted source edges out and keep the rest linked where identifiable; otherwise break it off (listed in `broken_links` with why). Deleting part of a sketch pattern releases it: the copies left stay as ordinary geometry (listed in `released_patterns`); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.77.0 | metadata changed | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
