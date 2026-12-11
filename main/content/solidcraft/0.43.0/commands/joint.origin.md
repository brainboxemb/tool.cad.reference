{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "joint.origin",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/joint.origin.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/joint.origin.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/joint.origin.json)

## Input JSON Schema

Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given outright, that joints can then take for a side by its name. Give one of \`face\`, \`circle\`, \`edge\`, \`point\` or \`frame\`; a face or circle given by its name is found again by name, so the origin follows its face as the design changes. Keys that apply only to some of these (\`on\` and \`corner\` to an edge; \`end\` to a circle; \`body\` to a name) are read only then.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | [` OriginAxis `](#input-json-schema-type-originaxis) | No | The axis to sit on: \`X\`, \`Y\` or \`Z\`, \`o:\<ids\>/origin/\<item\>\` (a placement's origin axis), a construction axis's name, or an axis definition object. Read when no \`edge\` or \`point\` is given, after \`plane\`. |  |
| ` body ` | ` string \| null ` | No | With a face or circle given by its name: the body the face is on. | default: ` null ` |
| ` circle ` | [` OriginFace `](#input-json-schema-type-originface) | No | The centre of a round end: a point on its wall or rim, the end's centre, or the round face's name. |  |
| ` corner ` | [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` null ` | No | With \`edge\`: a point near one end of the edge, for the corner there (x and y along its two edges into the face), found again by name. |  |
| ` edge ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | No | A point on an edge of a planar face: the edge's middle, z out of the face, y into it. |  |
| ` end ` | ` string ` | No | With \`circle\`: the end, by the name of the face across its rim there. Default: the end nearer the pick. Refused for any other origin; for a circle given as a point with \`z\` it is not checked. |  |
| ` face ` | [` OriginFace `](#input-json-schema-type-originface) | No | The centre of a planar face: a point on it, or its name. The first of \`face\` and \`circle\` given by name wins; then the first given as a point of \`face\`, \`circle\`, \`edge\` and \`point\`. |  |
| ` frame ` | [` OriginFrame `](#input-json-schema-type-originframe) | No | An explicit frame, read only when no point is given in \`face\`, \`circle\`, \`edge\` or \`point\`. |  |
| ` name ` | ` string \| null ` | No | The origin's name. Default: \`Joint Origin\` and the first number no origin's name has. Blank text gives the default. A name already taken is refused. | default: ` null ` |
| ` occurrence ` | [` OccurrenceKey `](#input-json-schema-type-occurrencekey) | No | The occurrence the origin is on, by id or name. Default: found from the point, or the named face's component. |  |
| ` on ` | [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` null ` | No | With \`edge\`: a point on the face to use. Default: the larger planar face beside the edge. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | The placement picked on: occurrence ids from the top of the assembly down, ending at \`occurrence\`, so a part in a sub-assembly placed more than once is on that copy. Default: the occurrence's first placement, or with no occurrence the placement nearest the pick. |  |
| ` plane ` | [` OriginPlane `](#input-json-schema-type-originplane) | No | The plane to sit on: \`XY\`, \`XZ\` or \`YZ\` (the design's own), \`o:\<ids\>/origin/\<item\>\` (a placement's origin plane), a construction plane's name, or a plane definition object. Read before the other keys: an origin with \`plane\` sits on the plane. |  |
| ` point ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | No | A point: the frame's origin there, z along \`z\` (default: the world's z), x along \`x\`. |  |
| ` x ` | [` OriginX `](#input-json-schema-type-originx) \| ` null ` | No | The frame's x, its turn about z: a direction, a face's name or \{face\}. Read for a \`face\`, a \`circle\` and a \`point\` (a direction there). Default: chosen from z alone, or the x the face's frame has now. |  |
| ` z ` | [` WorldDirection `](#input-json-schema-type-worlddirection) \| ` null ` | No | The frame's z, a direction in world coordinates, instead of the face's normal. Read for an \`edge\` (then along the edge when it runs that way), a \`circle\` given as a point (the way out of its end) and a \`point\`. |  |


### Structure: ` corner `

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` null `

### Structure: ` on `

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` null `

### Structure: ` path `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` x `

- ` anyOf 1 ` — [` OriginX `](#input-json-schema-type-originx)
- ` anyOf 2 ` — ` null `

### Structure: ` z `

- ` anyOf 1 ` — [` WorldDirection `](#input-json-schema-type-worlddirection)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OriginAxis

` string ` \| ` object `

An axis to sit on: "X", "Y" or "Z", "o:\<ids\>/origin/\<item\>" (a placement's origin axis), a construction axis's name, or an axis definition object.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type OriginFace

[` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string `

A point in world coordinates, or a face's name as model.faces lists it (1 to 16384 characters).

- ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
- ` anyOf 2 ` — ` string `: minLength: ` 1 `

#### Input JSON Schema type OriginFrame

` object `

An explicit frame in world coordinates.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | Yes | The frame's origin. |  |
| ` z ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | Yes | The frame's z axis. |  |
| ` x ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | No | The frame's x axis. Default: chosen from z. |  |


#### Input JSON Schema type OriginPlane

` string ` \| ` object `

A plane to sit on: "XY", "XZ" or "YZ" (the design's own), "o:\<ids\>/origin/\<item\>" (a placement's origin plane), a construction plane's name, or a plane definition object.

- ` anyOf 1 ` — ` string `: minLength: ` 1 `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type OriginX

[` WorldDirection `](#input-json-schema-type-worlddirection) \| ` string ` \| ` object `

A direction \[x, y, z\] in world coordinates (for a point origin also \{x, y, z\}), a face's name, or \{face: a point on a face of the origin's component, or its name\}: a direction, the way to another hole's axis or a plane's normal.

- ` anyOf 1 ` — [` WorldDirection `](#input-json-schema-type-worlddirection)
- ` anyOf 2 ` — ` string `: minLength: ` 1 `
- ` anyOf 3 ` — ` object `
    - ` face ` — [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string ` (required in this object)
        - ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `

#### Input JSON Schema type WorldDirection

` array ` of (` number `) \| ` object `

A direction \[x, y, z\] or \{x, y, z\} of numbers below 1e9 in size, not the zero vector.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

#### Input JSON Schema type WorldPoint

` array ` of (` number `) \| ` object `

A point \[x, y, z\] in mm, or \{x, y, z\}, each number below 1e9 in size.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrenceKey": {
      "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
      "type": [
        "number",
        "string"
      ]
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OriginAxis": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "type": "object"
        }
      ],
      "description": "An axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
    },
    "OriginFace": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A point in world coordinates, or a face's name as model.faces lists it (1 to 16384 characters)."
    },
    "OriginFrame": {
      "description": "An explicit frame in world coordinates.",
      "properties": {
        "origin": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldPoint"
            }
          ],
          "description": "The frame's origin."
        },
        "x": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldDirection"
            }
          ],
          "description": "The frame's x axis. Default: chosen from z."
        },
        "z": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldDirection"
            }
          ],
          "description": "The frame's z axis."
        }
      },
      "required": [
        "origin",
        "z"
      ],
      "type": "object"
    },
    "OriginPlane": {
      "anyOf": [
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "type": "object"
        }
      ],
      "description": "A plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
    },
    "OriginX": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldDirection"
        },
        {
          "minLength": 1,
          "type": "string"
        },
        {
          "properties": {
            "face": {
              "anyOf": [
                {
                  "$ref": "#/$defs/WorldPoint"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ]
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ],
      "description": "A direction [x, y, z] in world coordinates (for a point origin also {x, y, z}), a face's name, or {face: a point on a face of the origin's component, or its name}: a direction, the way to another hole's axis or a plane's normal."
    },
    "WorldDirection": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A direction [x, y, z] or {x, y, z} of numbers below 1e9 in size, not the zero vector."
    },
    "WorldPoint": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A point [x, y, z] in mm, or {x, y, z}, each number below 1e9 in size."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "face"
      ]
    },
    {
      "required": [
        "circle"
      ]
    },
    {
      "required": [
        "edge"
      ]
    },
    {
      "required": [
        "point"
      ]
    },
    {
      "required": [
        "plane"
      ]
    },
    {
      "required": [
        "axis"
      ]
    },
    {
      "required": [
        "frame"
      ]
    }
  ],
  "description": "Make a named joint origin: a frame on a face, a round edge, an edge, a point, or given\noutright, that joints can then take for a side by its name. Give one of `face`, `circle`,\n`edge`, `point` or `frame`; a face or circle given by its name is found again by name, so the\norigin follows its face as the design changes. Keys that apply only to some of these (`on` and\n`corner` to an edge; `end` to a circle; `body` to a name) are read only then.",
  "properties": {
    "axis": {
      "$ref": "#/$defs/OriginAxis",
      "description": "The axis to sit on: `X`, `Y` or `Z`, `o:<ids>/origin/<item>` (a placement's origin axis),\na construction axis's name, or an axis definition object. Read when no `edge` or `point`\nis given, after `plane`."
    },
    "body": {
      "default": null,
      "description": "With a face or circle given by its name: the body the face is on.",
      "type": [
        "string",
        "null"
      ]
    },
    "circle": {
      "$ref": "#/$defs/OriginFace",
      "description": "The centre of a round end: a point on its wall or rim, the end's centre, or the round\nface's name."
    },
    "corner": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `edge`: a point near one end of the edge, for the corner there (x and y along its two\nedges into the face), found again by name."
    },
    "edge": {
      "$ref": "#/$defs/WorldPoint",
      "description": "A point on an edge of a planar face: the edge's middle, z out of the face, y into it."
    },
    "end": {
      "description": "With `circle`: the end, by the name of the face across its rim there. Default: the end\nnearer the pick. Refused for any other origin; for a circle given as a point with `z` it\nis not checked.",
      "type": "string"
    },
    "face": {
      "$ref": "#/$defs/OriginFace",
      "description": "The centre of a planar face: a point on it, or its name. The first of `face` and `circle`\ngiven by name wins; then the first given as a point of `face`, `circle`, `edge` and `point`."
    },
    "frame": {
      "$ref": "#/$defs/OriginFrame",
      "description": "An explicit frame, read only when no point is given in `face`, `circle`, `edge` or `point`."
    },
    "name": {
      "default": null,
      "description": "The origin's name. Default: `Joint Origin` and the first number no origin's name has.\nBlank text gives the default. A name already taken is refused.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceKey",
      "description": "The occurrence the origin is on, by id or name. Default: found from the point, or the\nnamed face's component."
    },
    "on": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldPoint"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `edge`: a point on the face to use. Default: the larger planar face beside the edge."
    },
    "path": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "The placement picked on: occurrence ids from the top of the assembly down, ending at\n`occurrence`, so a part in a sub-assembly placed more than once is on that copy. Default:\nthe occurrence's first placement, or with no occurrence the placement nearest the pick."
    },
    "plane": {
      "$ref": "#/$defs/OriginPlane",
      "description": "The plane to sit on: `XY`, `XZ` or `YZ` (the design's own), `o:<ids>/origin/<item>` (a\nplacement's origin plane), a construction plane's name, or a plane definition object. Read\nbefore the other keys: an origin with `plane` sits on the plane."
    },
    "point": {
      "$ref": "#/$defs/WorldPoint",
      "description": "A point: the frame's origin there, z along `z` (default: the world's z), x along `x`."
    },
    "x": {
      "anyOf": [
        {
          "$ref": "#/$defs/OriginX"
        },
        {
          "type": "null"
        }
      ],
      "description": "The frame's x, its turn about z: a direction, a face's name or {face}. Read for a `face`,\na `circle` and a `point` (a direction there). Default: chosen from z alone, or the x the\nface's frame has now."
    },
    "z": {
      "anyOf": [
        {
          "$ref": "#/$defs/WorldDirection"
        },
        {
          "type": "null"
        }
      ],
      "description": "The frame's z, a direction in world coordinates, instead of the face's normal. Read for an\n`edge` (then along the edge when it runs that way), a `circle` given as a point (the way\nout of its end) and a `point`."
    }
  },
  "title": "MakeJointOriginParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.origin\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` string ` | Yes | The new joint origin's name, as joints take it for a side. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.origin` returns.",
  "properties": {
    "origin": {
      "description": "The new joint origin's name, as joints take it for a side.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "origin"
  ],
  "title": "MakeJointOriginResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?, occurrence?: id|name (default: from the pick, or the named face's component), path?: [occurrence ids from the root] (the placement picked on, ending at the occurrence: a part in a sub-assembly placed more than once is then on that copy; default: the occurrence's first placement, or with no occurrence the placement nearest the pick), face: [x,y,z] | "<name>" (centre of a planar face) | circle: [x,y,z] | "<name>" (centre of a round end: a point on its wall or rim, the end's centre, or the round face's name as model.faces lists it) | edge: [x,y,z] (a point on an edge of a planar face: the edge's middle, z out of the face, y into it; on?: [x,y,z] a point on the face (default: the larger planar face beside the edge); corner?: [x,y,z] near one end: the corner there, x and y along its two edges into the face; found again by name, so it follows the face as it changes size; z?: [x,y,z] the frame's z instead of the face's normal, along the edge when it runs that way, x chosen from z: an edge or corner picked as it is, kept as a point where it can't be found by name) | point: [x,y,z], z?: [x,y,z] | plane: "XY"|"XZ"|"YZ"|"o:<ids>/origin/<item>"|"<name>" | axis: "X"|"Y"|"Z"|"o:<ids>/origin/<item>"|"<name>"; a circle's z?: [x,y,z] (a round edge's centre with the way out of it: its end by name when that is the frame it shows, else a point there); body?: the named face's body; end?: "<name>" (a circle's end: the face across its rim there; default the end nearer the pick); x?: [x,y,z] (a direction, world) | "<face name>" | {face: [x,y,z]} (the frame's x: a direction, a plane's normal, or the way to another hole's axis; keeps a round origin's turn; a point's x is a direction, laid square to its z, default: chosen from z alone). Faces are kept by name: the origin follows its face, and a circle its end, when the design changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "joint_origin",
  "id": "joint.origin",
  "label": "Joint Origin",
  "panel": "CREATE",
  "params": "name?, occurrence?: id|name (default: from the pick, or the named face's component), path?: [occurrence ids from the root] (the placement picked on, ending at the occurrence: a part in a sub-assembly placed more than once is then on that copy; default: the occurrence's first placement, or with no occurrence the placement nearest the pick), face: [x,y,z] | \"<name>\" (centre of a planar face) | circle: [x,y,z] | \"<name>\" (centre of a round end: a point on its wall or rim, the end's centre, or the round face's name as model.faces lists it) | edge: [x,y,z] (a point on an edge of a planar face: the edge's middle, z out of the face, y into it; on?: [x,y,z] a point on the face (default: the larger planar face beside the edge); corner?: [x,y,z] near one end: the corner there, x and y along its two edges into the face; found again by name, so it follows the face as it changes size; z?: [x,y,z] the frame's z instead of the face's normal, along the edge when it runs that way, x chosen from z: an edge or corner picked as it is, kept as a point where it can't be found by name) | point: [x,y,z], z?: [x,y,z] | plane: \"XY\"|\"XZ\"|\"YZ\"|\"o:<ids>/origin/<item>\"|\"<name>\" | axis: \"X\"|\"Y\"|\"Z\"|\"o:<ids>/origin/<item>\"|\"<name>\"; a circle's z?: [x,y,z] (a round edge's centre with the way out of it: its end by name when that is the frame it shows, else a point there); body?: the named face's body; end?: \"<name>\" (a circle's end: the face across its rim there; default the end nearer the pick); x?: [x,y,z] (a direction, world) | \"<face name>\" | {face: [x,y,z]} (the frame's x: a direction, a plane's normal, or the way to another hole's axis; keeps a round origin's turn; a point's x is a direction, laid square to its z, default: chosen from z alone). Faces are kept by name: the origin follows its face, and a circle its end, when the design changes",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.origin.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.origin.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.origin.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.origin.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.origin.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/joint.origin.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/joint.origin.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.origin.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/joint.origin.md) | unchanged | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/joint.origin.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.origin.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
