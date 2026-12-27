{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "solid.parting_draft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-solid.parting_draft.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.parting_draft.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/PartingDraftMethod/oneOf ` | See value pair 1 | See value pair 1 |
| ` /properties/angle/description ` | ` "The draft angle, more than 0 deg and less than 45 deg." ` | ` "The angle on the side the plane normal points to, more than 0 deg and less than 45 deg." ` |
| ` /properties/angle2 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/AngleExpr"}, {"type": "null"}], "description": "The angle on the opposite side, in the same range. Omit to use `angle` on both sides."} `` |

#### Value pair 1: ` /$defs/PartingDraftMethod/oneOf `

**0.73.0**

```json
[
  {
    "const": "enlarge",
    "description": "Both sides grow to one outline at the parting line; the taller side's far end keeps its\nsize. The draft adds material.",
    "type": "string"
  },
  {
    "const": "shrink",
    "description": "The walls keep their size at the parting line and get smaller toward the far ends. The\ndraft removes material.",
    "type": "string"
  }
]
```

**0.74.0**

```json
[
  {
    "const": "enlarge",
    "description": "Both sides grow to one outline at the parting line. The side that needs more growth\nkeeps its size at the far end. The draft adds material.",
    "type": "string"
  },
  {
    "const": "shrink",
    "description": "The walls keep their size at the parting line and get smaller toward the far ends. The\ndraft removes material.",
    "type": "string"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
