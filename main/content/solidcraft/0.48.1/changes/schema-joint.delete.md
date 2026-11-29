{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.delete.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.delete.md)

[Current command](../commands/joint.delete.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/JointProblem/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OccurrenceDof/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

#### Value pair 3: ` /anyOf `

**0.45.0**

```json
[
  {
    "description": "A joint origin (`origin`).",
    "properties": {
      "deleted_origin": {
        "description": "The origin's name.",
        "type": "string"
      },
      "joints": {
        "description": "How many joints there are (the joints are not deleted with it).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "deleted_origin",
      "joints"
    ],
    "type": "object"
  },
  {
    "description": "A motion link (`link`).",
    "properties": {
      "deleted_link": {
        "description": "The link's index.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "deleted_link"
    ],
    "type": "object"
  },
  {
    "description": "A joint, with the motion links it was in; the rest is re-solved.",
    "properties": {
      "conflicts": {
        "description": "The joints that disagree with the placement found through others.",
        "items": {
          "$ref": "#/$defs/JointProblem"
        },
        "type": "array"
      },
      "deleted": {
        "description": "The joint's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "dof": {
        "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
        "items": {
          "$ref": "#/$defs/OccurrenceDof"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "errors": {
        "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
        "items": {
          "$ref": "#/$defs/JointProblem"
        },
        "type": "array"
      },
      "fixed": {
        "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "conflicts",
      "errors",
      "deleted"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "description": "A joint origin (`origin`).",
    "properties": {
      "deleted_origin": {
        "description": "The origin's name.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "joints": {
        "description": "How many joints there are (the joints are not deleted with it).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "deleted_origin",
      "joints"
    ],
    "type": "object"
  },
  {
    "description": "A motion link (`link`).",
    "properties": {
      "deleted_link": {
        "description": "The link's index.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted_link"
    ],
    "type": "object"
  },
  {
    "description": "A joint, with the motion links it was in; the rest is re-solved.",
    "properties": {
      "conflicts": {
        "description": "The joints that disagree with the placement found through others.",
        "items": {
          "$ref": "#/$defs/JointProblem"
        },
        "type": "array"
      },
      "deleted": {
        "description": "The joint's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "dof": {
        "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
        "items": {
          "$ref": "#/$defs/OccurrenceDof"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "errors": {
        "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
        "items": {
          "$ref": "#/$defs/JointProblem"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "fixed": {
        "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "conflicts",
      "errors",
      "deleted"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
