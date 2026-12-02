{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/axis/$ref ` | ` "#/$defs/Point3" ` | ` "#/$defs/Direction3" ` |
| ` /properties/flexible ` | See value pair 4 | See value pair 4 |
| ` /properties/structure ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/Direction3 `

**0.52.0**

Not present.

**0.53.0**

```json
{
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
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /description `

**0.52.0**

```json
"Insert a design file as a new component linked to it: its solid bodies as placed in that\ndesign, and a copy of its design properties. The link remembers the file, so\n`component.update_links` can read it again. One undo step. With `reuse`, a design already\nlinked gets another placement instead of another link."
```

**0.53.0**

```json
"Insert a design file as a new component linked to it: its solid bodies as placed in that\ndesign, and a copy of its design properties. The link remembers the file, so\n`component.update_links` can read it again. One undo step. With `reuse`, a design already\nlinked gets another occurrence instead of another link.\n\nA design that has components of its own (an assembly) comes in as a subassembly: its\ncomponents and their occurrences are kept as components inside the new one, each with its\npart properties, so a bill of materials counts them. They stay where that design has them\nand the subassembly moves as one, also by a joint made to one of its components. With\n`flexible`, the design's own joints are joints here too, for the occurrence made."
```

#### Value pair 4: ` /properties/flexible `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "Flexible: the design's own joints are joints here too, on this occurrence's own copy of\nits components, so they move by them. Default: false, which is rigid: they stay as the\ndesign was saved and it moves as one. Each occurrence is one or the other on its own\n(also with `reuse`). It keeps the design's components as `structure` does, and can't go\nwith `structure: false`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 5: ` /properties/structure `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": null,
  "description": "Keep the design's own components as components inside the new one (a linked\nsubassembly). Default: false: every body goes into the one new component, whatever\ncomponents the design has. `flexible` keeps them too.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.52.0**

```json
[
  {
    "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
    "properties": {
      "component": {
        "description": "The linked component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrence": {
        "description": "The new placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "occurrence",
      "component"
    ],
    "type": "object"
  },
  {
    "description": "A new component, linked to the file.",
    "properties": {
      "bodies": {
        "description": "The bodies the link brought in.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The new component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "created_bodies": {
        "description": "The same bodies, as the commands that make bodies report them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The Import feature that holds the bodies, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "path": {
        "description": "The file as the link stores it (relative to this design's folder when it is saved).\nEmpty when the design came from the session and has no file yet.",
        "type": "string"
      },
      "warnings": {
        "description": "What the design file gave that did not come in (such as mesh bodies).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "feature",
      "path",
      "bodies",
      "created_bodies",
      "warnings"
    ],
    "type": "object"
  }
]
```

**0.53.0**

```json
[
  {
    "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
    "properties": {
      "component": {
        "description": "The linked component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "joints": {
        "description": "The design's joints made here for the new occurrence, when it was asked for flexible\nand the design has any.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "occurrence": {
        "description": "The new placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "warnings": {
        "description": "What of the call the link did not take, and what did not come across.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrence",
      "component"
    ],
    "type": "object"
  },
  {
    "description": "A new component, linked to the file.",
    "properties": {
      "bodies": {
        "description": "The bodies the link brought in.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The new component, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "created_bodies": {
        "description": "The same bodies, as the commands that make bodies report them.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The Import feature that holds the bodies, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "joints": {
        "description": "The design's joints made here, when the link is flexible and the design has any.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "description": "The component's name.",
        "type": "string"
      },
      "occurrence": {
        "description": "Its placement, by id.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "path": {
        "description": "The file as the link stores it (relative to this design's folder when it is saved).\nEmpty when the design came from the session and has no file yet.",
        "type": "string"
      },
      "subcomponents": {
        "description": "The components made inside the new one for the design's own components, when it\nhas any.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "warnings": {
        "description": "What the design file gave that did not come in (such as mesh bodies).",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "component",
      "occurrence",
      "name",
      "feature",
      "path",
      "bodies",
      "created_bodies",
      "warnings"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
