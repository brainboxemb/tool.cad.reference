{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "joint.reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-joint.reach.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/joint.reach.md)

[Current command](../commands/joint.reach.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/OccurrencePath ` | **Not present** | ` {"description": "An exact placement path: 1 to 64 occurrence ids from the root down.", "items": {"maximum": 18446744073709551615, "minimum": 0, "type": "integer"}, "maxItems": 64, "minItems": 1, "type": "array"} ` |
| ` /properties/path ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/path `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/OccurrencePath"
    },
    {
      "type": "null"
    }
  ],
  "description": "The copy of the occurrence to move: occurrence ids from the top of the assembly down,\nending at `occurrence`. For an occurrence inside a sub-assembly placed more than once:\neach occurrence of a linked subassembly has its own copy of what is inside it. Default:\nthe occurrence's first placement."
}
```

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

Native metadata comparison only; runtime compatibility is not verified.
