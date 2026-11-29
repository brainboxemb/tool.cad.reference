{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.reach.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.reach.md)

[Current command](../commands/joint.reach.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ReachStarts ` | See value pair 1 | See value pair 1 |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/from ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/ReachStarts `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Joints and the values each starts from, as joint.list gives them (degrees and mm), one value for each of the joint's coordinates.",
  "items": {
    "properties": {
      "joint": {
        "$ref": "#/$defs/JointKey"
      },
      "values": {
        "items": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "type": "array"
      }
    },
    "required": [
      "joint",
      "values"
    ],
    "type": "object"
  },
  "maxItems": 1000,
  "type": "array"
}
```

#### Value pair 2: ` /description `

**0.45.0**

```json
"Move an occurrence's point to a place in the world by changing the values of the joints on its\nchain, from where they are to the nearest pose within their limits, through motion links and\nkeeping closed loops closed as joint.drive does (contact sets are not checked). With `z` the\noccurrence's axis is turned to point that way too. Reaches as far as it can: the reply says how\nclose it got and what stopped it."
```

**0.48.1**

```json
"Move an occurrence's point to a place in the world by changing the values of the joints on its\nchain, from where they are to the nearest pose within their limits, through motion links and\nkeeping closed loops closed as joint.drive does. With contact sets on, the joints stop where\ntwo parts of a set would pass into each other (`stopped_by_contact`). With `z` the\noccurrence's axis is turned to point that way too. Reaches as far as it can: the reply says how\nclose it got and what stopped it."
```

#### Value pair 3: ` /properties/from `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "$ref": "#/$defs/ReachStarts",
  "description": "The values some joints start from instead of the design's (at most 1000): the pose the last\nframe of a drag showed, so the one reach that applies the drag ends where the view showed\nit. With contact sets on, refused unless every value is already the design's, as the move\nto it would not be checked for contact. Default: every joint starts where the design has it."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ContactStop/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/JointProblem/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/LimitStop/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NamedValue/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OccurrenceDof/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ReachLoopStop/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/ReachedJoint/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
