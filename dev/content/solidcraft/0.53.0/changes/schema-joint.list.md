{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "joint.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-joint.list.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/joint.list.md)

[Current command](../commands/joint.list.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/ConflictJoint ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConflictKind ` | See value pair 2 | See value pair 2 |
| ` /$defs/ConflictOccurrence ` | See value pair 3 | See value pair 3 |
| ` /$defs/ConflictOrigin ` | See value pair 4 | See value pair 4 |
| ` /$defs/JointProblem/properties/joints ` | **Not present** | ` {"description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.", "items": {"$ref": "#/$defs/ConflictJoint"}, "type": "array"} ` |
| ` /$defs/JointProblem/properties/kind ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ConflictKind"}, {"type": "null"}], "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."} ` |
| ` /$defs/JointProblem/properties/message ` | **Not present** | `` {"description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.", "type": ["string", "null"]} `` |
| ` /$defs/JointProblem/properties/occurrences ` | **Not present** | ` {"description": "For a conflict: the occurrences of that loop, around it.", "items": {"$ref": "#/$defs/ConflictOccurrence"}, "type": "array"} ` |
| ` /$defs/JointProblem/properties/origins ` | **Not present** | ` {"description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.", "items": {"$ref": "#/$defs/ConflictOrigin"}, "type": "array"} ` |
| ` /$defs/LinkInfo/properties/carried_cam ` | See value pair 10 | See value pair 10 |
| ` /$defs/ListedJoint/properties/a_inside ` | **Not present** | `` {"description": "The occurrences inside `a`, by id, down to the one side a is on: that copy of it. Left\nout for a side on `a` itself.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} `` |
| ` /$defs/ListedJoint/properties/b_inside ` | **Not present** | `` {"description": "The occurrences inside `b`, by id, down to the one side b is on. Left out for a side on\n`b` itself.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} `` |
| ` /$defs/ListedJoint/properties/offset_axis_world ` | See value pair 13 | See value pair 13 |
| ` /$defs/ListedJoint/required ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "offset_xy", "suppressed", "visible", "frame_a", "frame_b"] ` | ` ["id", "name", "type", "a", "b", "values", "flip", "offset", "offset_xy", "suppressed", "visible", "offset_axis_world", "frame_a", "frame_b"] ` |

#### Value pair 1: ` /$defs/ConflictJoint `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A joint of a conflicting loop.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/ConflictKind `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "What a conflict is.",
  "oneOf": [
    {
      "const": "both_parts_held",
      "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
      "type": "string"
    },
    {
      "const": "over_constrained_loop",
      "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
      "type": "string"
    },
    {
      "const": "loop_cannot_stay_closed",
      "description": "The loop meets at the values but would have to come apart on the way to them.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /$defs/ConflictOccurrence `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "An occurrence of a conflicting loop.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The occurrence, by id (0 is the root).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name (`root` for the root).",
      "type": "string"
    }
  },
  "required": [
    "id",
    "name"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ConflictOrigin `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint the origin belongs to, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrence": {
      "description": "The occurrence the origin is on, by id (0 is the root).",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "occurrence_name": {
      "description": "That occurrence's name.",
      "type": "string"
    },
    "references": {
      "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "side": {
      "description": "The joint's side: `a` or `b`.",
      "type": "string"
    }
  },
  "required": [
    "joint",
    "side",
    "occurrence",
    "occurrence_name",
    "references"
  ],
  "type": "object"
}
```

#### Value pair 10: ` /$defs/LinkInfo/properties/carried_cam `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The link is a cam of a linked design, between the joints a flexible occurrence of it has\nhere. It follows the travel that design worked out, has a `lift` and no `coupling`, and\ncan't be changed here: change the cam in the linked design, then update the link.",
  "type": "boolean"
}
```

#### Value pair 13: ` /$defs/ListedJoint/properties/offset_axis_world `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The direction in the world along which `offset` is measured (a's frame z), `null` when a's\norigin is lost: a positive `offset` puts b that far along it (#24112).",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
