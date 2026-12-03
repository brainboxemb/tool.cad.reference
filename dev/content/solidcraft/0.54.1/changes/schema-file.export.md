{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.export.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export.md)

[Current command](../commands/file.export.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/RobotPose ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/expand_linked ` | See value pair 3 | See value pair 3 |
| ` /properties/kinematics ` | **Not present** | ` {"default": null, "description": "SDF only: write every link and joint of the assembly, not the one link the bodies make.\nDefault: false.", "type": ["boolean", "null"]} ` |
| ` /properties/pose ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/RobotPose"}, {"type": "null"}], "description": "URDF, MJCF and SDF only: the joint values the file is written at, `current` or `reference`\n(every joint at its zero, moved into its limits). Default: current."} `` |

#### Value pair 1: ` /$defs/RobotPose `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The joint values a robot file is written at (`pose`).",
  "oneOf": [
    {
      "const": "current",
      "description": "The design as it is now.",
      "type": "string"
    },
    {
      "const": "reference",
      "description": "Every joint at its zero, moved into its limits, motion links applied.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /description `

**0.53.0**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\ndesign JSON the complete document."
```

**0.54.1**

```json
"Export bodies, or the whole design, to a file. `format` names the format; without it the\npath's extension does. STL, OBJ and 3MF take `quality` or `chord` (and 3MF `objects`); URDF takes\n`mesh_prefix`, `effort`, `velocity`, `mimic`, `place_meshes`, `images`, `quality` and `chord` and, as MJCF does, exports the whole\nassembly; SDF takes `name`, `static`, `model_uris`, `quality` and `chord` and writes a model folder;\nURDF, MJCF and SDF also take `expand_linked` (the linked designs' own links and joints) and\n`pose` (`current` or `reference`), and SDF `kinematics` (every link and joint instead of one\nlink); with any of them the reply carries `report`; design JSON the complete document."
```

#### Value pair 3: ` /properties/expand_linked `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "URDF, MJCF and SDF only: read the designs linked components name and put their links,\njoints, motion links, joint dynamics and physical overrides into the robot, in place of one\nwelded block each (SDF: implies `kinematics`). Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/ExpandedJointReport ` | See value pair 1 | See value pair 1 |
| ` /$defs/MjcfExportResult/properties/report ` | See value pair 2 | See value pair 2 |
| ` /$defs/RobotExportReport ` | See value pair 3 | See value pair 3 |
| ` /$defs/SdfExportResult/properties/joints ` | **Not present** | `` {"description": "With `kinematics` or `expand_linked`: how many joints the model has.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/SdfExportResult/properties/links ` | **Not present** | `` {"description": "With `kinematics` or `expand_linked`: how many links the model has (`bodies` counts those\nwith a mesh).", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /$defs/SdfExportResult/properties/report ` | See value pair 6 | See value pair 6 |
| ` /$defs/SkippedJointReport ` | See value pair 7 | See value pair 7 |
| ` /$defs/UrdfExportResult/properties/report ` | See value pair 8 | See value pair 8 |
| ` /$defs/WeldedComponentReport ` | See value pair 9 | See value pair 9 |

#### Value pair 1: ` /$defs/ExpandedJointReport `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A joint of an expanded linked design.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint's own name in its design.",
      "type": "string"
    },
    "kind": {
      "description": "The joint's kind in the design: `revolute`, `slider`, `rigid`...",
      "type": "string"
    },
    "name": {
      "description": "The element's name in the file.",
      "type": "string"
    },
    "occurrence_path": {
      "description": "The placement path of the linked design it came from, `A/B` for a design linked in `B`\ninside a design linked as `A`.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "joint",
    "occurrence_path",
    "kind"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/MjcfExportResult/properties/report `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RobotExportReport"
    },
    {
      "type": "null"
    }
  ],
  "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons (a loop MJCF holds as a constraint is not one), and the components held as one\nwelded block. Only when the call gave `expand_linked` or `pose`."
}
```

#### Value pair 3: ` /$defs/RobotExportReport `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "What a robot export (URDF, MJCF, SDF with its kinematics) did with the design's joints and\nlinked designs.",
  "properties": {
    "expanded": {
      "description": "The joints that came out of expanded linked designs (`expand_linked`).",
      "items": {
        "$ref": "#/$defs/ExpandedJointReport"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "skipped": {
      "description": "The joints the file does not hold as joints, and why: one that closes a loop (MJCF holds\nthose it can as equality constraints), a relation with no joint of its own, a suppressed\none, one whose origins do not resolve.",
      "items": {
        "$ref": "#/$defs/SkippedJointReport"
      },
      "type": "array"
    },
    "welded": {
      "description": "The components held as one welded block: a linked design that was not expanded (with the\nreason), and a placement fixed where it is because no joint reaches it.",
      "items": {
        "$ref": "#/$defs/WeldedComponentReport"
      },
      "type": "array"
    }
  },
  "required": [
    "expanded",
    "skipped",
    "welded"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/SdfExportResult/properties/report `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RobotExportReport"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `kinematics` or `expand_linked`: the joints that came out of expanded linked designs,\nthe joints left out with their reasons, and the components held as one welded block."
}
```

#### Value pair 7: ` /$defs/SkippedJointReport `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A joint a robot file leaves out or holds fixed.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint's name in its design.",
      "type": "string"
    },
    "occurrence_path": {
      "description": "The placement path of the linked design it is in; empty for the design itself.",
      "type": "string"
    },
    "reason": {
      "type": "string"
    }
  },
  "required": [
    "joint",
    "occurrence_path",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 8: ` /$defs/UrdfExportResult/properties/report `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RobotExportReport"
    },
    {
      "type": "null"
    }
  ],
  "description": "The joints that came out of expanded linked designs, the joints left out with their\nreasons, and the components held as one welded block. Only when the call gave\n`expand_linked` or `pose`."
}
```

#### Value pair 9: ` /$defs/WeldedComponentReport `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "A component the file holds as one welded block.",
  "properties": {
    "component": {
      "description": "The component's name, or the link's.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence_path": {
      "description": "The placement path of the linked design it is in; empty for the design itself.",
      "type": "string"
    },
    "reason": {
      "type": "string"
    }
  },
  "required": [
    "component",
    "occurrence_path",
    "reason"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
