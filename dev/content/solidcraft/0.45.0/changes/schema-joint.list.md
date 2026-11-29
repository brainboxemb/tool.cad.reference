{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-joint.list.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.list.md)

[Current command](../commands/joint.list.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs ` | See value pair 1 | See value pair 1 |
| ` /description ` | ` "List the joints, motion links and joint origins, with the solve." ` | `` "List the joints, motion links and joint origins, with the solve. With no filter every joint is\nlisted, as always; the filters keep a joint only when it passes all of them, and `omitted` then\ncounts what they left out." `` |
| ` /properties/dof_free_only ` | **Not present** | `` {"default": null, "description": "In `dof`, list only the occurrences that can still move (dof above 0); `omitted.dof`\ncounts the others. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/exclude_rigid ` | **Not present** | ` {"default": null, "description": "Leave out every rigid joint. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/exclude_rigid_groups ` | See value pair 5 | See value pair 5 |
| ` /properties/kinds ` | **Not present** | `` {"description": "Keep only joints of these types (as the reply's `type` names them). Default: every type.", "items": {"$ref": "#/$defs/JointType"}, "type": ["array", "null"]} `` |
| ` /properties/moving_only ` | **Not present** | ` {"default": null, "description": "Keep only joints that let something move: leave out rigid joints and suppressed joints (a\nsuppressed joint places nothing). Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/occurrences ` | See value pair 8 | See value pair 8 |
| ` /properties/summary ` | **Not present** | `` {"default": null, "description": "Add `summary`: every joint counted by type, the suppressed ones, and the rigid joints that\nhold components' contents, one row per component. Default: false.", "type": ["boolean", "null"]} `` |

#### Value pair 1: ` /$defs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "JointType": {
    "description": "A joint's type: rigid, revolute (turns), slider (slides), cylindrical (both), pin_slot, planar or ball; or a relation that ties only some directions or points, made where the parts are: parallel, perpendicular, angle, point_on_plane, point_on_line or line_on_plane. Case, spaces, `_` and `-` are ignored, and rotate, slide, square, point_on_face, point_on_axis and line_on_face are also taken.",
    "examples": [
      "rigid",
      "revolute",
      "slider",
      "cylindrical",
      "pin_slot",
      "planar",
      "ball",
      "parallel",
      "perpendicular",
      "angle",
      "point_on_plane",
      "point_on_line",
      "line_on_plane",
      "rotate",
      "slide",
      "square",
      "point_on_face",
      "point_on_axis",
      "line_on_face"
    ],
    "type": "string"
  },
  "OccurrenceKey": {
    "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
    "type": [
      "number",
      "string"
    ]
  }
}
```

#### Value pair 5: ` /properties/exclude_rigid_groups `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "default": null,
  "description": "Leave out the rigid joints that hold a component's contents together (an imported\nassembly's placements: both ends inside the same component other than the root, as\n`component.unlock` removes them). Rigid joints between top-level parts stay. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 8: ` /properties/occurrences `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "Keep only joints with an end at one of these occurrences (by id or name) or at an\noccurrence placed inside one, at any depth (a component placed twice shares its contents,\nso they count for both); `dof` then lists only those occurrences. The root (0) matches\nonly joints on the root itself. Default: every joint.",
  "items": {
    "$ref": "#/$defs/OccurrenceKey"
  },
  "type": [
    "array",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/JointSummary ` | See value pair 1 | See value pair 1 |
| ` /$defs/ListedJoint/properties/offset_xy ` | **Not present** | ` {"description": "The offsets along a's frame x and y, in mm, before the joint's motion.", "items": {"format": "double", "type": "number"}, "maxItems": 2, "minItems": 2, "type": "array"} ` |
| ` /$defs/ListedJoint/required ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "suppressed", "visible", "frame_a", "frame_b"] ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "offset_xy", "suppressed", "visible", "frame_a", "frame_b"] ` |
| ` /$defs/ListedRigidGroup ` | See value pair 4 | See value pair 4 |
| ` /$defs/MoreRigidGroups ` | See value pair 5 | See value pair 5 |
| ` /$defs/Omitted ` | See value pair 6 | See value pair 6 |
| ` /$defs/RigidGroupSummary ` | See value pair 7 | See value pair 7 |
| ` /properties/floating/description ` | ` "Joint chains joined to nothing grounded." ` | ` "Joint chains joined to nothing grounded (with a joint filter, only the chains holding a\njoint it keeps)." ` |
| ` /properties/omitted ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Omitted"}, {"type": "null"}], "description": "What the filters left out. Left out when nothing was."} ` |
| ` /properties/rigid_groups ` | **Not present** | ` {"description": "Every rigid group: the parts an import placed, held where they are in their parents, one\nrow however many parts it holds. Absent when there are none.", "items": {"$ref": "#/$defs/ListedRigidGroup"}, "type": "array"} ` |
| ` /properties/summary ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/JointSummary"}, {"type": "null"}], "description": "Every joint in a few numbers, with `summary`."} `` |

#### Value pair 1: ` /$defs/JointSummary `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "Every joint in a few numbers, for an assembly too large to read row by row.",
  "properties": {
    "by_type": {
      "additionalProperties": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "description": "How many of each type (as `type` names them).",
      "type": "object"
    },
    "joints": {
      "description": "How many joints there are.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "more_rigid_groups": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoreRigidGroups"
        },
        {
          "type": "null"
        }
      ],
      "description": "The components past the first 20 in `rigid_groups`, counted. Left out when there are none."
    },
    "rigid_groups": {
      "description": "The rigid joints that hold components' contents together (an imported assembly's\nplacements), one row per component: the innermost component holding both ends of each.\nThe largest first, at most 20.",
      "items": {
        "$ref": "#/$defs/RigidGroupSummary"
      },
      "type": "array"
    },
    "suppressed": {
      "description": "How many are suppressed.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "joints",
    "by_type",
    "suppressed",
    "rigid_groups"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ListedRigidGroup `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "additionalProperties": false,
  "description": "A rigid group as `joint.list` gives it.",
  "properties": {
    "component": {
      "description": "The import's component; `component.unlock` on it releases the parts.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "id": {
      "description": "Its id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "members": {
      "description": "How many occurrences it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name: the component's when it was made.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name",
    "component",
    "members"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/MoreRigidGroups `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The smaller rigid groups a summary counts instead of listing.",
  "properties": {
    "groups": {
      "description": "How many components.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "How many rigid joints they hold between them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "groups",
    "joints"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/Omitted `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The rows a filter left out of a reply, counted so that a caller knows they are there.",
  "properties": {
    "by_type": {
      "additionalProperties": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "description": "Those joints by type (as `type` names them).",
      "type": "object"
    },
    "dof": {
      "description": "How many occurrences were left out of `dof`.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "floating": {
      "description": "How many floating chains were left out.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "How many joints were left out.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "type": "object"
}
```

#### Value pair 7: ` /$defs/RigidGroupSummary `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "The rigid joints holding one component's contents together.",
  "properties": {
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "How many rigid joints hold its contents.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "members": {
      "description": "How many occurrences they tie together.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    }
  },
  "required": [
    "component",
    "name",
    "joints",
    "members"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
