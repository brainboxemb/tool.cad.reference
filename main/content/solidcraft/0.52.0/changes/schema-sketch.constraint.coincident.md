{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.constraint.coincident — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.constraint.coincident.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.constraint.coincident.md)

[Current command](../commands/sketch.constraint.coincident.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.50.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "A coincident (or point-on-curve) constraint was added."
  },
  {
    "description": "The two points were already coincident, or the two lines already collinear: nothing was added.",
    "properties": {
      "constraint": {
        "description": "The constraint that already joins them.",
        "type": "string"
      },
      "existing": {
        "description": "Always `true`.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "existing",
      "sketch"
    ],
    "type": "object"
  },
  {
    "description": "Two circles or arcs: the second now lies on the first (a Concentric and an Equal\nconstraint; one of them is left out when it was already there).",
    "properties": {
      "constraint": {
        "description": "The first constraint added.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

**0.52.0**

```json
[
  {
    "$ref": "#/$defs/Constrained",
    "description": "A coincident (or point-on-curve) constraint was added."
  },
  {
    "description": "Two plain points were merged into one shared sketch point (or already shared it).",
    "properties": {
      "existing": {
        "description": "`true` when the two points already shared the same point.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "point": {
        "description": "The surviving shared point id.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "point",
      "sketch"
    ],
    "type": "object"
  },
  {
    "description": "The two points were already coincident, or the two lines already collinear: nothing was added.",
    "properties": {
      "constraint": {
        "description": "The constraint that already joins them.",
        "type": "string"
      },
      "existing": {
        "description": "Always `true`.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "existing",
      "sketch"
    ],
    "type": "object"
  },
  {
    "description": "Two circles or arcs: the second now lies on the first (a Concentric and an Equal\nconstraint; one of them is left out when it was already there).",
    "properties": {
      "constraint": {
        "description": "The first constraint added.",
        "type": "string"
      },
      "constraints": {
        "description": "Every constraint added.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "constraints",
      "sketch"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
