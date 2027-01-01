{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.project",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.project.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.project.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.project.json)

## Input JSON Schema

Bring model edges, faces, bodies, other sketches' curves and points, the origin, an axis or a plane into the active sketch as linked reference geometry: fixed, drawn purple and updated when the upstream geometry changes. What the sketch already shows (the border of its face, an edge projected before) is skipped and listed in \`already\_projected\`; a call that adds nothing is refused. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` construction ` | ` boolean ` | No | Make the created curves construction geometry (dashed, left out of profiles; they stay linked). Default: the "Project references as construction geometry" preference, off. |  |
| ` projection_link ` | ` boolean ` | No | Keep the geometry linked to its source (true), or make it normal sketch geometry at once (false: the replies' \`link\` is then null). Default: true. |  |
| ` ref ` | [` ProjectRefs `](#input-json-schema-type-projectrefs) | No | The same as \`refs\`, used only when \`refs\` is not given. |  |
| ` refs ` | [` ProjectRefs `](#input-json-schema-type-projectrefs) | No | What to project: one reference or a list. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) | No | The sketch to project into, by id or name (default: the one being edited), such as a model annotation plane's (RFC 0025), which is never opened for editing. |  |
| ` strict_occurrence_references ` | ` boolean ` | No | Require a path for repeated sketch sources and refuse another placement of the receiving component or a part inside it. Default: false, keep main's ordinary link for these inputs. | default: ` false ` |


### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type ProjectRef

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

a reference: \`\{"edge": \[x, y, z\], "body"?\}\` (the edge through that point), \`\{"face": \[x, y, z\], "body"?\}\` (the edges of the face), \`\{"vertex": \[x, y, z\], "body"?\}\`, \`\{"body": name\}\` (its silhouette or outline), \`\{"feature": id or name\}\` (every live body of an upstream feature, tracked across rebuilds), \`\{"sketch": id or name, "curve": id\}\` or \`\{"sketch": id or name, "point": id\}\` (a curve or point of another sketch), \`"origin"\` or \`\{"origin": …\}\`, \`\{"axis": "X"\|"Y"\|"Z"\|a construction axis's name\|a component's origin axis, "o:\<ids\>/origin/X"\}\`, \`\{"plane": "XY"\|"XZ"\|"YZ"\|a plane's name\}\`; text alone is \`origin\`, X, Y, Z (any case) or a body's name

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` body ` — ` string `: The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `: The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` body ` — ` string `: The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 5 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — ` number \| string ` (required in this object)
- ` anyOf 6 ` — ` object `
    - ` point ` — ` string ` (required in this object)
    - ` sketch ` — ` number \| string ` (required in this object)
- ` anyOf 7 ` — ` object `
    - ` body ` — ` string ` (required in this object)
- ` anyOf 8 ` — ` object `
    - ` feature ` — ` number \| string ` (required in this object)
- ` anyOf 9 ` — ` object `
    - ` axis ` — ` string ` (required in this object)
- ` anyOf 10 ` — ` object `
    - ` plane ` — ` string ` (required in this object)
- ` anyOf 11 ` — ` object `

#### Input JSON Schema type ProjectRefs

[` ProjectRef `](#input-json-schema-type-projectref) \| ` array ` of ([` ProjectRef `](#input-json-schema-type-projectref))

One reference or a non-empty list of them (the first 1000 count).

- ` anyOf 1 ` — [` ProjectRef `](#input-json-schema-type-projectref)
- ` anyOf 2 ` — ` array ` of ([` ProjectRef `](#input-json-schema-type-projectref)): minItems: ` 1 `
    - ` Array item ` — [` ProjectRef `](#input-json-schema-type-projectref)

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "ProjectRef": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
              "type": "string"
            },
            "edge": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only: the handler reads anything else as left out, which the schema does not take.",
              "type": "string"
            },
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        },
        {
          "properties": {
            "point": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "point"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            }
          },
          "required": [
            "body"
          ],
          "type": "object"
        },
        {
          "properties": {
            "feature": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "feature"
          ],
          "type": "object"
        },
        {
          "properties": {
            "axis": {
              "type": "string"
            }
          },
          "required": [
            "axis"
          ],
          "type": "object"
        },
        {
          "properties": {
            "plane": {
              "type": "string"
            }
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "required": [
            "origin"
          ],
          "type": "object"
        }
      ],
      "description": "a reference: `{\"edge\": [x, y, z], \"body\"?}` (the edge through that point), `{\"face\": [x, y, z], \"body\"?}` (the edges of the face), `{\"vertex\": [x, y, z], \"body\"?}`, `{\"body\": name}` (its silhouette or outline), `{\"feature\": id or name}` (every live body of an upstream feature, tracked across rebuilds), `{\"sketch\": id or name, \"curve\": id}` or `{\"sketch\": id or name, \"point\": id}` (a curve or point of another sketch), `\"origin\"` or `{\"origin\": …}`, `{\"axis\": \"X\"|\"Y\"|\"Z\"|a construction axis's name|a component's origin axis, \"o:<ids>/origin/X\"}`, `{\"plane\": \"XY\"|\"XZ\"|\"YZ\"|a plane's name}`; text alone is `origin`, X, Y, Z (any case) or a body's name"
    },
    "ProjectRefs": {
      "anyOf": [
        {
          "$ref": "#/$defs/ProjectRef"
        },
        {
          "items": {
            "$ref": "#/$defs/ProjectRef"
          },
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "One reference or a non-empty list of them (the first 1000 count)."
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
  "anyOf": [
    {
      "required": [
        "refs"
      ]
    },
    {
      "required": [
        "ref"
      ]
    }
  ],
  "description": "Bring model edges, faces, bodies, other sketches' curves and points, the origin, an axis or a\nplane into the active sketch as linked reference geometry: fixed, drawn purple and updated\nwhen the upstream geometry changes. What the sketch already shows (the border of its face, an\nedge projected before) is skipped and listed in `already_projected`; a call that adds nothing is\nrefused. One undo step.",
  "properties": {
    "construction": {
      "description": "Make the created curves construction geometry (dashed, left out of profiles; they stay\nlinked). Default: the \"Project references as construction geometry\" preference, off.",
      "type": "boolean"
    },
    "projection_link": {
      "description": "Keep the geometry linked to its source (true), or make it normal sketch geometry at once\n(false: the replies' `link` is then null). Default: true.",
      "type": "boolean"
    },
    "ref": {
      "$ref": "#/$defs/ProjectRefs",
      "description": "The same as `refs`, used only when `refs` is not given."
    },
    "refs": {
      "$ref": "#/$defs/ProjectRefs",
      "description": "What to project: one reference or a list."
    },
    "sketch": {
      "$ref": "#/$defs/SketchTarget",
      "description": "The sketch to project into, by id or name (default: the one being edited), such as a model\nannotation plane's (RFC 0025), which is never opened for editing."
    },
    "strict_occurrence_references": {
      "default": false,
      "description": "Require a path for repeated sketch sources and refuse another placement of the receiving\ncomponent or a part inside it. Default: false, keep main's ordinary link for these inputs.",
      "type": "boolean"
    }
  },
  "title": "ProjectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.project\`, \`sketch.intersect\` and \`sketch.include\_3d\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` links ` | ` array ` of ([` ProjectedLink `](#output-json-schema-type-projectedlink)) | Yes | One entry for each reference that added something, in order. |  |
| ` already_projected ` | ` array ` of (` string `) | No | What was left out because the sketch shows it already (\`sketch.project\` only). |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` projects_to_nothing ` | ` array ` of (` string `) | No | What was left out because it has no line on the sketch plane: a plane parallel to it, the sketch's own plane among them, picked with references that do project (#34442). |  |
| ` warning ` | ` string \| null ` | No | Set when \`refs\` lists more references than one call reads: how many were ignored. |  |


### Structure: ` already_projected `

- ` Array item ` — ` string `

### Structure: ` links `

- ` Array item ` — [` ProjectedLink `](#output-json-schema-type-projectedlink)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` projects_to_nothing `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ProjectedLink

` object `

One link a projection made, and what it brought into the sketch.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` link ` | ` string \| null ` | Yes | The link's id (\`j1\`); null when \`projection\_link\` was false: the geometry is normal sketch geometry then. |  |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ProjectedLink": {
      "description": "One link a projection made, and what it brought into the sketch.",
      "properties": {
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
          "description": "The link's id (`j1`); null when `projection_link` was false: the geometry is normal sketch\ngeometry then.",
          "type": [
            "string",
            "null"
          ]
        },
        "points": {
          "description": "The ids of the points it made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "link",
        "curves",
        "points"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.project`, `sketch.intersect` and `sketch.include_3d` return.",
  "properties": {
    "already_projected": {
      "description": "What was left out because the sketch shows it already (`sketch.project` only).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "links": {
      "description": "One entry for each reference that added something, in order.",
      "items": {
        "$ref": "#/$defs/ProjectedLink"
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
    "projects_to_nothing": {
      "description": "What was left out because it has no line on the sketch plane: a plane parallel to it, the\nsketch's own plane among them, picked with references that do project (#34442).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "Set when `refs` lists more references than one call reads: how many were ignored.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "links"
  ],
  "title": "ProjectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
refs: [{edge: [x,y,z], body?} | {face: [x,y,z], body?} (its edge loops) | {body: name} (silhouette) | {vertex: [x,y,z], body?} | {sketch, curve} | {sketch, point} | {point: name} (a construction point) | "origin" | {axis: X|Y|Z|name} | {plane: XY|XZ|YZ|name}]; to project a copy other than a component's first placement, give the model ref path: [occurrence ids from the root] or name the copy's body (body: "Block (Part:2)"), otherwise the point is looked for at the first placement; projection_link?: bool (default true); construction?: bool (default the session's preference, off: the created curves are construction geometry); strict_occurrence_references?: bool (default false: keep ordinary links for ambiguous sketch sources and other placements of the receiving component; true requires a path for repeated sketch sources and refuses other placements of the receiving component or parts inside them); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "project",
  "id": "sketch.project",
  "label": "Project",
  "panel": "REFERENCE",
  "params": "refs: [{edge: [x,y,z], body?} | {face: [x,y,z], body?} (its edge loops) | {body: name} (silhouette) | {vertex: [x,y,z], body?} | {sketch, curve} | {sketch, point} | {point: name} (a construction point) | \"origin\" | {axis: X|Y|Z|name} | {plane: XY|XZ|YZ|name}]; to project a copy other than a component's first placement, give the model ref path: [occurrence ids from the root] or name the copy's body (body: \"Block (Part:2)\"), otherwise the point is looked for at the first placement; projection_link?: bool (default true); construction?: bool (default the session's preference, off: the created curves are construction geometry); strict_occurrence_references?: bool (default false: keep ordinary links for ambiguous sketch sources and other placements of the receiving component; true requires a path for repeated sketch sources and refuses other placements of the receiving component or parts inside them); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Reference",
      "in_menu": false,
      "label": "Project",
      "tab": "Sketch"
    }
  ],
  "shortcut": "P",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
