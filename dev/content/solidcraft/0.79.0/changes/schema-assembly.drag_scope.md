{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "assembly.drag_scope — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-assembly.drag_scope.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.drag_scope.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DragScope/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/scope/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DragScope/oneOf `

**0.77.0**

```json
[
  {
    "const": "assembly",
    "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
    "type": "string"
  },
  {
    "const": "subassembly",
    "description": "Only the joints inside the subassembly the part sits in move.",
    "type": "string"
  },
  {
    "const": "joint",
    "description": "Only the part's own joint moves.",
    "type": "string"
  },
  {
    "const": "none",
    "description": "No part moves: the drag selects with a rectangle.",
    "type": "string"
  }
]
```

**0.79.0**

```json
[
  {
    "const": "assembly",
    "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
    "type": "string"
  },
  {
    "const": "subassembly",
    "description": "Only the joints inside the subassembly the part sits in move.",
    "type": "string"
  },
  {
    "const": "joint",
    "description": "Only the part's own joint moves.",
    "type": "string"
  },
  {
    "const": "active",
    "description": "In Assemble mode, what sits directly in the active component moves, each subassembly as\none group; what is outside the active component stays.",
    "type": "string"
  },
  {
    "const": "none",
    "description": "No part moves: the drag selects with a rectangle.",
    "type": "string"
  }
]
```

#### Value pair 2: ` /properties/scope/description `

**0.77.0**

```json
"`assembly` (every joint on the part's chain moves), `subassembly` (only the joints inside\nthe subassembly it sits in), `joint` (only its own joint) or `none` (no part moves: the\ndrag selects with a rectangle)."
```

**0.79.0**

```json
"`assembly` (every joint on the part's chain moves), `subassembly` (only the joints inside\nthe subassembly it sits in), `joint` (only its own joint), `active` (in Assemble mode, what\nsits directly in the active component, each subassembly as one group) or `none` (no part\nmoves: the drag selects with a rectangle)."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DragScope/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/DragScope/oneOf `

**0.77.0**

```json
[
  {
    "const": "assembly",
    "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
    "type": "string"
  },
  {
    "const": "subassembly",
    "description": "Only the joints inside the subassembly the part sits in move.",
    "type": "string"
  },
  {
    "const": "joint",
    "description": "Only the part's own joint moves.",
    "type": "string"
  },
  {
    "const": "none",
    "description": "No part moves: the drag selects with a rectangle.",
    "type": "string"
  }
]
```

**0.79.0**

```json
[
  {
    "const": "assembly",
    "description": "Every joint on the part's chain moves (`joint.reach`'s `chain`).",
    "type": "string"
  },
  {
    "const": "subassembly",
    "description": "Only the joints inside the subassembly the part sits in move.",
    "type": "string"
  },
  {
    "const": "joint",
    "description": "Only the part's own joint moves.",
    "type": "string"
  },
  {
    "const": "active",
    "description": "In Assemble mode, what sits directly in the active component moves, each subassembly as\none group; what is outside the active component stays.",
    "type": "string"
  },
  {
    "const": "none",
    "description": "No part moves: the drag selects with a rectangle.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
