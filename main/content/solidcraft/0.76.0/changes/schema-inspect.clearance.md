{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "inspect.clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-inspect.clearance.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.clearance.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/review ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/review `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "default": null,
  "description": "True says of each pair found what became of it since the last saved check\n(`assembly.clash_review.save_check`): new, changed, open, to fix or accepted, and lists the\nsaved findings that are fixed or could not be checked. `clearance`, `min_volume`,\n`tolerance`, `skip_within`, `envelopes` and `ignore_thread_engagement` are then the saved\ncheck's where they are left out. Only reads. Default false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/ClashChange ` | See value pair 1 | See value pair 1 |
| ` /$defs/ClashDecisionState ` | See value pair 2 | See value pair 2 |
| ` /$defs/ClashState ` | See value pair 3 | See value pair 3 |
| ` /$defs/ClashValue ` | See value pair 4 | See value pair 4 |
| ` /$defs/FixedPair ` | See value pair 5 | See value pair 5 |
| ` /$defs/IntendedPair ` | See value pair 6 | See value pair 6 |
| ` /$defs/NearPair ` | See value pair 7 | See value pair 7 |
| ` /$defs/NotCheckedPair ` | See value pair 8 | See value pair 8 |
| ` /$defs/Overlap ` | See value pair 9 | See value pair 9 |
| ` /$defs/PairReview ` | See value pair 10 | See value pair 10 |
| ` /$defs/ReviewCounts ` | See value pair 11 | See value pair 11 |
| ` /$defs/ReviewSummary ` | See value pair 12 | See value pair 12 |
| ` /$defs/Reviewed ` | See value pair 13 | See value pair 13 |
| ` /$defs/Reviewed2 ` | See value pair 14 | See value pair 14 |
| ` /$defs/Reviewed3 ` | See value pair 15 | See value pair 15 |
| ` /$defs/SavedCheck ` | See value pair 16 | See value pair 16 |
| ` /properties/intended/items/$ref ` | ` "#/$defs/IntendedPair" ` | ` "#/$defs/Reviewed3" ` |
| ` /properties/near/items/$ref ` | ` "#/$defs/NearPair" ` | ` "#/$defs/Reviewed2" ` |
| ` /properties/overlaps/items/$ref ` | ` "#/$defs/Overlap" ` | ` "#/$defs/Reviewed" ` |
| ` /properties/review ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/ReviewSummary"}, {"type": "null"}], "description": "With `review`: how the check compares with the last saved one. Absent without it."} `` |

#### Value pair 1: ` /$defs/ClashChange `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "What changed about a pair.",
  "oneOf": [
    {
      "const": "moved",
      "description": "The overlap is at another place of one of the bodies, also round a centre that stayed, or\nthe bodies moved against each other, by more than 0.1 mm (`moved_mm`). The overlap or gap\nmay be another one as well.",
      "type": "string"
    },
    {
      "const": "value",
      "description": "The shared volume or the gap differs by more than 1 % and by more than the check's\n`min_volume` or `tolerance`.",
      "type": "string"
    }
  ]
}
```

#### Value pair 2: ` /$defs/ClashDecisionState `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "What a person decided about a pair.",
  "oneOf": [
    {
      "const": "accepted",
      "description": "They are meant to meet. The same as an intended contact (`assembly.intended_contact.add`).",
      "type": "string"
    },
    {
      "const": "to_fix",
      "description": "A clash to be fixed.",
      "type": "string"
    },
    {
      "const": "open",
      "description": "Not settled yet.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /$defs/ClashState `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A pair's state, seen from the last saved check.",
  "oneOf": [
    {
      "const": "new",
      "description": "Not in the last saved check, and nothing decided.",
      "type": "string"
    },
    {
      "const": "changed",
      "description": "The overlap, the gap or the place is another one than the one decided on, or than the one\nin the last saved check when nothing was decided.",
      "type": "string"
    },
    {
      "const": "open",
      "description": "As it was, and not settled.",
      "type": "string"
    },
    {
      "const": "to_fix",
      "description": "As it was, to be fixed.",
      "type": "string"
    },
    {
      "const": "accepted",
      "description": "As it was, accepted.",
      "type": "string"
    },
    {
      "const": "fixed",
      "description": "In the last saved check, and measured clear now.",
      "type": "string"
    },
    {
      "const": "not_checked",
      "description": "In the last saved check, or decided, and not measured by this check. Never read as fixed.",
      "type": "string"
    }
  ]
}
```

#### Value pair 4: ` /$defs/ClashValue `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "What a check compares a pair with: the overlap or the gap it had.",
  "properties": {
    "center": {
      "description": "Where that volume had its centre.",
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
    },
    "distance_mm": {
      "description": "How far apart they were, when they did not overlap (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "volume_mm3": {
      "description": "The volume the two shared, when they overlapped (mm³).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 5: ` /$defs/FixedPair `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A saved finding that is gone.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "decision": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashDecisionState"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gone": {
      "description": "Which of the two the design no longer has, by the name it had. Absent when it has both.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "type": [
        "string",
        "null"
      ]
    },
    "was": {
      "$ref": "#/$defs/ClashValue",
      "description": "The overlap or gap it had."
    }
  },
  "required": [
    "a",
    "b",
    "was"
  ],
  "type": "object"
}
```

#### Value pair 6: ` /$defs/IntendedPair `

**0.75.0**

```json
{
  "description": "A pair that overlaps or is too close, declared intended.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "distance_mm": {
      "description": "How far apart they are, when they do not overlap (mm; 0 in contact).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why the two are meant to meet, as declared.",
      "type": "string"
    },
    "saved": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedContactSides"
        },
        {
          "type": "null"
        }
      ],
      "description": "The saved intended contact that covers the pair, its two sides as saved. To remove it,\npass each side's value to `assembly.intended_contact.remove` as `a` and `b` (a body's\nname from `body` or `gone_body`, an occurrence's id from `occurrence`), not the object\nthat holds it. Absent when the pair was declared for this session only\n(`inspect.interference`'s `exclude_pairs` with a reason), which is not saved; present\nbeside `session` when the pair is both saved and declared for the session."
    },
    "session": {
      "description": "True when the pair is declared for this session (`inspect.interference`'s\n`exclude_pairs` with a reason): that reason is the one shown, and removing the saved\ncontact leaves the pair intended until the session ends. Absent otherwise.",
      "type": "boolean"
    },
    "volume_mm3": {
      "description": "The volume they share, when they overlap (mm³).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "a",
    "b",
    "reason"
  ],
  "type": "object"
}
```

**0.76.0**

Not present.

#### Value pair 7: ` /$defs/NearPair `

**0.75.0**

```json
{
  "description": "Two bodies closer than `clearance`.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "distance_mm": {
      "format": "double",
      "type": "number"
    },
    "exact": {
      "description": "`false` when measured on the meshes; absent when measured on the exact faces and edges.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The nearest point on `a`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "overlap_mm3": {
      "description": "For a contact: the volume they share, below `min_volume` (mm³).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "to": {
      "description": "The nearest point on `b`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "a",
    "b",
    "distance_mm",
    "from",
    "to"
  ],
  "type": "object"
}
```

**0.76.0**

Not present.

#### Value pair 8: ` /$defs/NotCheckedPair `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A pair that was not checked.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "decision": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashDecisionState"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "type": [
        "string",
        "null"
      ]
    },
    "was": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashValue"
        },
        {
          "type": "null"
        }
      ],
      "description": "The overlap or gap saved of it; absent for a pair the last saved check did not find."
    },
    "why": {
      "description": "Why it was not.",
      "type": "string"
    }
  },
  "required": [
    "a",
    "b",
    "why"
  ],
  "type": "object"
}
```

#### Value pair 9: ` /$defs/Overlap `

**0.75.0**

```json
{
  "description": "Two bodies that overlap.",
  "properties": {
    "a": {
      "type": "string"
    },
    "area_mm2": {
      "description": "The area of the shared volume's surface (mm²).",
      "format": "double",
      "type": "number"
    },
    "b": {
      "type": "string"
    },
    "bbox": {
      "$ref": "#/$defs/OverlapBounds"
    },
    "center": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "volume_mm3": {
      "description": "The volume they share (mm³).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "a",
    "b",
    "volume_mm3",
    "area_mm2",
    "bbox",
    "center"
  ],
  "type": "object"
}
```

**0.76.0**

Not present.

#### Value pair 10: ` /$defs/PairReview `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "What became of a pair since the last saved check.",
  "properties": {
    "change": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashChange"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a changed pair: what changed."
    },
    "decision": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashDecisionState"
        },
        {
          "type": "null"
        }
      ],
      "description": "What was decided about the pair; absent when nobody did."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved_mm": {
      "description": "For a pair that moved: how far (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "reason": {
      "description": "The reason saved with the decision.",
      "type": [
        "string",
        "null"
      ]
    },
    "state": {
      "$ref": "#/$defs/ClashState"
    },
    "was": {
      "anyOf": [
        {
          "$ref": "#/$defs/ClashValue"
        },
        {
          "type": "null"
        }
      ],
      "description": "For a changed pair: the overlap or gap it is compared with."
    }
  },
  "required": [
    "state"
  ],
  "type": "object"
}
```

#### Value pair 11: ` /$defs/ReviewCounts `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "How many pairs are in each state.",
  "properties": {
    "accepted": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "changed": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "new": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "not_checked": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "open": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "to_fix": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "new",
    "changed",
    "open",
    "to_fix",
    "accepted",
    "fixed",
    "not_checked"
  ],
  "type": "object"
}
```

#### Value pair 12: ` /$defs/ReviewSummary `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "How a check compares with the last saved one.",
  "properties": {
    "compared_with": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedCheck"
        },
        {
          "type": "null"
        }
      ],
      "description": "The last saved check; absent when the design has none, and every pair nobody decided about\nis new."
    },
    "counts": {
      "$ref": "#/$defs/ReviewCounts"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fixed": {
      "description": "The saved findings that are gone: their bodies were measured clear of each other, or one of\nthem is not in the design any more (`gone`).",
      "items": {
        "$ref": "#/$defs/FixedPair"
      },
      "type": "array"
    },
    "not_checked": {
      "description": "The saved findings this check does not answer, and the pairs of `unchecked`, with why.",
      "items": {
        "$ref": "#/$defs/NotCheckedPair"
      },
      "type": "array"
    }
  },
  "required": [
    "counts",
    "fixed",
    "not_checked"
  ],
  "type": "object"
}
```

#### Value pair 13: ` /$defs/Reviewed `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A pair found, and with `review` what became of it since the last saved check.",
  "properties": {
    "a": {
      "type": "string"
    },
    "area_mm2": {
      "description": "The area of the shared volume's surface (mm²).",
      "format": "double",
      "type": "number"
    },
    "b": {
      "type": "string"
    },
    "bbox": {
      "$ref": "#/$defs/OverlapBounds"
    },
    "center": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "review": {
      "anyOf": [
        {
          "$ref": "#/$defs/PairReview"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `review`: the pair's state. Absent without it."
    },
    "volume_mm3": {
      "description": "The volume they share (mm³).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "a",
    "b",
    "volume_mm3",
    "area_mm2",
    "bbox",
    "center"
  ],
  "type": "object"
}
```

#### Value pair 14: ` /$defs/Reviewed2 `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A pair found, and with `review` what became of it since the last saved check.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "distance_mm": {
      "format": "double",
      "type": "number"
    },
    "exact": {
      "description": "`false` when measured on the meshes; absent when measured on the exact faces and edges.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The nearest point on `a`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "overlap_mm3": {
      "description": "For a contact: the volume they share, below `min_volume` (mm³).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "review": {
      "anyOf": [
        {
          "$ref": "#/$defs/PairReview"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `review`: the pair's state. Absent without it."
    },
    "to": {
      "description": "The nearest point on `b`.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "a",
    "b",
    "distance_mm",
    "from",
    "to"
  ],
  "type": "object"
}
```

#### Value pair 15: ` /$defs/Reviewed3 `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "A pair found, and with `review` what became of it since the last saved check.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "distance_mm": {
      "description": "How far apart they are, when they do not overlap (mm; 0 in contact).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why the two are meant to meet, as declared.",
      "type": "string"
    },
    "review": {
      "anyOf": [
        {
          "$ref": "#/$defs/PairReview"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `review`: the pair's state. Absent without it."
    },
    "saved": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedContactSides"
        },
        {
          "type": "null"
        }
      ],
      "description": "The saved intended contact that covers the pair, its two sides as saved. To remove it,\npass each side's value to `assembly.intended_contact.remove` as `a` and `b` (a body's\nname from `body` or `gone_body`, an occurrence's id from `occurrence`), not the object\nthat holds it. Absent when the pair was declared for this session only\n(`inspect.interference`'s `exclude_pairs` with a reason), which is not saved; present\nbeside `session` when the pair is both saved and declared for the session."
    },
    "session": {
      "description": "True when the pair is declared for this session (`inspect.interference`'s\n`exclude_pairs` with a reason): that reason is the one shown, and removing the saved\ncontact leaves the pair intended until the session ends. Absent otherwise.",
      "type": "boolean"
    },
    "volume_mm3": {
      "description": "The volume they share, when they overlap (mm³).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "a",
    "b",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 16: ` /$defs/SavedCheck `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "The saved check: its settings, as `inspect.clearance` takes them, and how much it found.",
  "properties": {
    "clearance": {
      "format": "double",
      "type": "number"
    },
    "configuration": {
      "description": "The configuration that was active. Absent for none.",
      "type": [
        "string",
        "null"
      ]
    },
    "envelopes": {
      "type": "boolean"
    },
    "findings": {
      "description": "How many findings are saved to compare with.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ignore_thread_engagement": {
      "type": "boolean"
    },
    "min_volume": {
      "format": "double",
      "type": "number"
    },
    "skip_within": {
      "type": [
        "string",
        "null"
      ]
    },
    "tolerance": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "clearance",
    "min_volume",
    "tolerance",
    "findings"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
