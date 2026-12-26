{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.drive — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.drive.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.drive.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/JointKeyList ` | **Not present** | ` {"description": "A list of joints, each by id or name.", "items": {"$ref": "#/$defs/JointKey"}, "maxItems": 1000, "type": "array"} ` |
| ` /properties/keep ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/keep `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "$ref": "#/$defs/JointKeyList",
  "description": "Joints that keep the values they have now while the rest of a closed loop follows: the\nsecond axis of a universal joint, say, while the first is driven. The drive stops where the\nloop cannot close with them there. Not the driven joint, nor one a motion link sets."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BudgetStop/properties/budget/description ` | `` "Which budget ran out: `samples`, `work` or `intersections`." `` | `` "Which budget ran out: `samples`, `work` or `intersections`; or `frame`, a reach's `frame_checks`." `` |
| ` /$defs/FollowedValue ` | See value pair 2 | See value pair 2 |
| ` /properties/followed ` | See value pair 3 | See value pair 3 |
| ` /properties/followed_omitted ` | **Not present** | `` {"description": "How many more there are than `followed` lists. Left out when it lists them all.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/reason/description ` | ` "Why the joint can move nothing: it is suppressed, its origins are lost, its chain joins\nnothing grounded, or, when nothing moved, the first held value's reason." ` | ` "Why the joint can move nothing: it is suppressed, its origins are lost, its chain joins\nnothing grounded, the position marker it is held from is rolled back, or, when nothing\nmoved, the first held value's reason." ` |

#### Value pair 2: ` /$defs/FollowedValue `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Another joint's value that a drive changed: the joint is in a closed loop with the driven one.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The value it had before the drive, in `unit`.",
      "format": "double",
      "type": "number"
    },
    "joint": {
      "description": "The joint, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "joint_name": {
      "description": "The joint's name.",
      "type": "string"
    },
    "name": {
      "description": "The coordinate's name.",
      "type": "string"
    },
    "to": {
      "description": "The value it has now, in `unit`.",
      "format": "double",
      "type": "number"
    },
    "unit": {
      "$ref": "#/$defs/ValueUnit",
      "description": "`deg` or `mm`."
    }
  },
  "required": [
    "joint",
    "joint_name",
    "name",
    "from",
    "to",
    "unit"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/followed `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The values of other joints the drive changed, because a closed loop joins them to the driven\none, at most 100. A value a motion link sets is not listed. Left out when there is none, and\nfor a `continuous` call. `keep` holds a joint where it is instead.",
  "items": {
    "$ref": "#/$defs/FollowedValue"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
