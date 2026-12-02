{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/joint.inspect.md)

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/ConflictJoint ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConflictKind ` | See value pair 2 | See value pair 2 |
| ` /$defs/ConflictOccurrence ` | See value pair 3 | See value pair 3 |
| ` /$defs/ConflictOrigin ` | See value pair 4 | See value pair 4 |
| ` /$defs/InspectedJoint/properties/conflict_details ` | **Not present** | ` {"description": "The loop behind each of its conflicts: the joints and occurrences around it and the origins\nthat close it, by name. Left out when it has no conflict.", "items": {"$ref": "#/$defs/JointProblem"}, "type": "array"} ` |
| ` /$defs/InspectedJoint/properties/offset_axis_world ` | See value pair 6 | See value pair 6 |
| ` /$defs/InspectedJoint/required ` | ` ["id", "name", "type", "suppressed", "visible", "flip", "offset", "offset_xy", "angle", "values", "dofs", "a", "b", "links", "errors", "conflicts"] ` | ` ["id", "name", "type", "suppressed", "visible", "flip", "offset", "offset_xy", "offset_axis_world", "angle", "values", "dofs", "a", "b", "links", "errors", "conflicts"] ` |
| ` /$defs/JointLink/properties/carried_cam ` | See value pair 8 | See value pair 8 |
| ` /$defs/JointProblem ` | See value pair 9 | See value pair 9 |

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

#### Value pair 6: ` /$defs/InspectedJoint/properties/offset_axis_world `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The direction in the world along which `offset` is measured (a's frame z), `null` when a's\norigin is lost (#24112).",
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

#### Value pair 8: ` /$defs/JointLink/properties/carried_cam `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "The link is a cam of a linked design, between the joints a flexible occurrence of it has\nhere. It follows the travel that design worked out, has a `lift` and no `coupling`, and\ncan't be changed here: change the cam in the linked design, then update the link.",
  "type": "boolean"
}
```

#### Value pair 9: ` /$defs/JointProblem `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A joint the solve reports: its id, name and why.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joint": {
      "description": "The joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "joints": {
      "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
      "items": {
        "$ref": "#/$defs/ConflictJoint"
      },
      "type": "array"
    },
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/ConflictKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
    },
    "message": {
      "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "description": "The joint's name.",
      "type": "string"
    },
    "occurrences": {
      "description": "For a conflict: the occurrences of that loop, around it.",
      "items": {
        "$ref": "#/$defs/ConflictOccurrence"
      },
      "type": "array"
    },
    "origins": {
      "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
      "items": {
        "$ref": "#/$defs/ConflictOrigin"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it conflicts or could not be applied.",
      "type": "string"
    }
  },
  "required": [
    "joint",
    "name",
    "why"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
