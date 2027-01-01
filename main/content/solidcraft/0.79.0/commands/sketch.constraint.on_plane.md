{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.on_plane",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.on_plane.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.on_plane.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.on_plane.json)

## Input JSON Schema

Hold 3D points on a plane.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plane ` | [` PlaneTarget `](#input-json-schema-type-planetarget) | Yes | The plane: an origin plane of the sketch's 3D space, a construction plane, or a planar model face. |  |
| ` point ` | ` string \| null ` | No | A 3D point ref: \`\<curve\>.start\`, \`.end\`, \`.through\`, \`.\<n\>\`, or a 3D point's id. | default: ` null ` |
| ` points ` | ` array \| null ` | No | Several 3D point refs, each held on the plane. | default: ` null ` |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — ` string `

### Referenced types

#### Input JSON Schema type PlaneTarget

` string ` \| ` object `

An origin plane (xy, yz or xz), a construction plane's name, or \{face: \[x,y,z\], body?\}: the planar model face through that point.

- ` oneOf 1 ` — ` string `: minLength: ` 1 `
- ` oneOf 2 ` — ` object `
    - ` body ` — ` string `
    - ` face ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PlaneTarget": {
      "description": "An origin plane (xy, yz or xz), a construction plane's name, or {face: [x,y,z], body?}: the planar model face through that point.",
      "oneOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "body": {
              "type": "string"
            },
            "face": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Hold 3D points on a plane.",
  "properties": {
    "plane": {
      "$ref": "#/$defs/PlaneTarget",
      "description": "The plane: an origin plane of the sketch's 3D space, a construction plane, or a planar\nmodel face."
    },
    "point": {
      "default": null,
      "description": "A 3D point ref: `<curve>.start`, `.end`, `.through`, `.<n>`, or a 3D point's id.",
      "type": [
        "string",
        "null"
      ]
    },
    "points": {
      "default": null,
      "description": "Several 3D point refs, each held on the plane.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "plane"
  ],
  "title": "OnPlaneParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.on\_plane\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraint ids, one per point (an existing one when the point already had it). |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.on_plane` returns.",
  "properties": {
    "constraints": {
      "description": "The constraint ids, one per point (an existing one when the point already had it).",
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraints",
    "sketch"
  ],
  "title": "OnPlaneResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
point: a 3D point ref (`w1.start`, `.end`, `.through`, `.<n>`, or a 3D point's id) | points: [refs]; plane: xy|yz|xz (the origin planes of the sketch's 3D space), a construction plane's name, or {face: [x,y,z], body?} (the planar model face through that point, kept by its face name). Holds each point on the plane; refused when that conflicts with the sketch's other 3D constraints. Returns one constraint id per point; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_coincident",
  "id": "sketch.constraint.on_plane",
  "label": "On Plane",
  "panel": "",
  "params": "point: a 3D point ref (`w1.start`, `.end`, `.through`, `.<n>`, or a 3D point's id) | points: [refs]; plane: xy|yz|xz (the origin planes of the sketch's 3D space), a construction plane's name, or {face: [x,y,z], body?} (the planar model face through that point, kept by its face name). Holds each point on the plane; refused when that conflicts with the sketch's other 3D constraints. Returns one constraint id per point; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
