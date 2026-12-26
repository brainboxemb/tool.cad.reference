{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.delete.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ConflictJoint ` | See value pair 1 | See value pair 1 |
| ` /$defs/ConflictKind ` | See value pair 2 | See value pair 2 |
| ` /$defs/ConflictOccurrence ` | See value pair 3 | See value pair 3 |
| ` /$defs/ConflictOrigin ` | See value pair 4 | See value pair 4 |
| ` /$defs/JointProblem ` | See value pair 5 | See value pair 5 |
| ` /properties/failing_joints ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /$defs/ConflictJoint `

**0.61.0**

Not present.

**0.73.0**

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

**0.61.0**

Not present.

**0.73.0**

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

**0.61.0**

Not present.

**0.73.0**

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

**0.61.0**

Not present.

**0.73.0**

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

#### Value pair 5: ` /$defs/JointProblem `

**0.61.0**

Not present.

**0.73.0**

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

#### Value pair 6: ` /properties/failing_joints `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Joints and mates that solved before and cannot now (the face, edge or origin they hold went),\nwith why, as `joint.solve` lists them in `errors`. They stay in the design. Absent when there\nare none.",
  "items": {
    "$ref": "#/$defs/JointProblem"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
