{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-file.export_sdf.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/file.export_sdf.md)

[Current command](../commands/file.export_sdf.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/RobotPose ` | See value pair 1 | See value pair 1 |
| ` /properties/expand_linked ` | See value pair 2 | See value pair 2 |
| ` /properties/kinematics ` | See value pair 3 | See value pair 3 |
| ` /properties/pose ` | See value pair 4 | See value pair 4 |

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

#### Value pair 2: ` /properties/expand_linked `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "Read the designs linked components name and put their links, joints, joint dynamics and\nphysical overrides into the model (motion links are not written: SDFormat 1.9 has none).\nImplies `kinematics`. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 3: ` /properties/kinematics `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "default": null,
  "description": "Write every link and joint of the assembly (limits, dynamics) in `model.sdf`, an STL mesh\nfor each link, instead of the one link the bodies make. Refused with `bodies` and written\nwithout decals. With it `static` defaults to false. Default: false, the one link, as before.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 4: ` /properties/pose `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/RobotPose"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `kinematics` or `expand_linked`: the joint values the links are written at, `current`\nor `reference` (every joint at its zero, moved into its limits). A joint's limits are\nwritten relative to that pose. Default: current."
}
```

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /properties/joints ` | **Not present** | `` {"description": "With `kinematics` or `expand_linked`: how many joints the model has.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/links ` | **Not present** | `` {"description": "With `kinematics` or `expand_linked`: how many links the model has (`bodies` counts those\nwith a mesh).", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/report ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "ExpandedJointReport": {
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
  },
  "RobotExportReport": {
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
  },
  "SkippedJointReport": {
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
  },
  "WeldedComponentReport": {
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
}
```

#### Value pair 4: ` /properties/report `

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

Native metadata comparison only; runtime compatibility is not verified.
