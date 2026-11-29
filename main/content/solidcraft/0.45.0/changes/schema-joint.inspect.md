{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.inspect.md)

[Current command](../commands/joint.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/JointType ` | See value pair 1 | See value pair 1 |
| ` /$defs/OccurrenceKey ` | **Not present** | `` {"description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.", "type": ["number", "string"]} `` |
| ` /properties/exclude_rigid ` | **Not present** | `` {"default": null, "description": "As `joint.list`'s: leave out every rigid joint. Not used with `joint`.", "type": ["boolean", "null"]} `` |
| ` /properties/exclude_rigid_groups ` | **Not present** | `` {"default": null, "description": "As `joint.list`'s: leave out the rigid joints that hold a component's contents together.\nNot used with `joint`.", "type": ["boolean", "null"]} `` |
| ` /properties/joint/description ` | ` "The joint, by id or name. Default: every joint." ` | ` "The joint, by id or name. Default: every joint the filters keep." ` |
| ` /properties/kinds ` | **Not present** | `` {"description": "As `joint.list`'s: only joints of these types. Not used with `joint`.", "items": {"$ref": "#/$defs/JointType"}, "type": ["array", "null"]} `` |
| ` /properties/moving_only ` | **Not present** | `` {"default": null, "description": "As `joint.list`'s: leave out rigid and suppressed joints. Not used with `joint`.", "type": ["boolean", "null"]} `` |
| ` /properties/occurrences ` | **Not present** | `` {"description": "As `joint.list`'s: only joints with an end at (or inside) one of these occurrences. Not\nused with `joint`.", "items": {"$ref": "#/$defs/OccurrenceKey"}, "type": ["array", "null"]} `` |

#### Value pair 1: ` /$defs/JointType `

**0.43.0**

Not present.

**0.45.0**

```json
{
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
}
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/InspectedJoint/properties/offset_xy ` | **Not present** | ` {"description": "The offsets along a's frame x and y, in mm, before the joint's motion.", "items": {"format": "double", "type": "number"}, "maxItems": 2, "minItems": 2, "type": "array"} ` |
| ` /$defs/InspectedJoint/required ` | ` ["id", "name", "type", "suppressed", "visible", "flip", "offset", "angle", "values", "dofs", "a", "b", "links", "errors", "conflicts"] ` | ` ["id", "name", "type", "suppressed", "visible", "flip", "offset", "offset_xy", "angle", "values", "dofs", "a", "b", "links", "errors", "conflicts"] ` |
| ` /$defs/Omitted ` | See value pair 3 | See value pair 3 |
| ` /properties/joints/description ` | ` "The joint asked for, or every joint." ` | ` "The joint asked for, or every joint the filters keep." ` |
| ` /properties/omitted ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Omitted"}, {"type": "null"}], "description": "What the filters left out. Left out when nothing was."} ` |

#### Value pair 3: ` /$defs/Omitted `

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

Native metadata comparison only; runtime compatibility is not verified.
