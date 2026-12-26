{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.clearance.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.clearance.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/IntendedPair ` | See value pair 1 | See value pair 1 |
| ` /$defs/SavedContactSide ` | See value pair 2 | See value pair 2 |
| ` /$defs/SavedContactSides ` | See value pair 3 | See value pair 3 |
| ` /$defs/ThreadHandMismatch ` | See value pair 4 | See value pair 4 |
| ` /properties/intended ` | See value pair 5 | See value pair 5 |
| ` /properties/thread_hand_mismatches ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /$defs/IntendedPair `

**0.61.0**

Not present.

**0.73.0**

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

#### Value pair 2: ` /$defs/SavedContactSide `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "One side of a saved intended contact: a body by name, an occurrence by id, or a body that is\ngone by the name it had. `assembly.intended_contact.remove` takes the value, not this object.",
  "properties": {
    "body": {
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gone_body": {
      "description": "A body side whose body is gone (another body was later renamed to its name): it matches\nno body.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrence": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 3: ` /$defs/SavedContactSides `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A saved intended contact's two sides as saved.",
  "properties": {
    "a": {
      "$ref": "#/$defs/SavedContactSide"
    },
    "b": {
      "$ref": "#/$defs/SavedContactSide"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "a",
    "b"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/ThreadHandMismatch `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A threaded part on the axis of a tapped hole of its size and pitch but of the other hand,\nsuch as a right-hand screw in a hole of a mirrored body (a body mirror makes a right-hand\nthread left-hand). Still a collision: it stays in the findings, `ignore_thread_engagement`\nor not. Shared by `inspect.clearance` and `inspect.interference`.",
  "properties": {
    "a": {
      "description": "The body with the external thread (the screw).",
      "type": "string"
    },
    "b": {
      "description": "The body with the internal thread (the tapped hole).",
      "type": "string"
    },
    "designation": {
      "description": "The thread's designation, as the screw records it (`M6`).",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole_hand": {
      "description": "The tapped hole's hand: `right`, `left` or `both`.",
      "type": "string"
    },
    "overlap_length_mm": {
      "description": "How far the two threaded stretches overlap along their common axis (mm).",
      "format": "double",
      "type": "number"
    },
    "screw_hand": {
      "description": "The screw's hand: `right`, `left` or `both`.",
      "type": "string"
    }
  },
  "required": [
    "a",
    "b",
    "designation",
    "screw_hand",
    "hole_hand",
    "overlap_length_mm"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/intended `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pairs that overlap or are closer than `clearance` but were declared intended, for the\nsession (`inspect.interference`'s `exclude_pairs` with a reason) or saved in the design\n(`assembly.intended_contact.add`): left out of `overlaps` and `near`. Absent when there are\nnone.",
  "items": {
    "$ref": "#/$defs/IntendedPair"
  },
  "type": "array"
}
```

#### Value pair 6: ` /properties/thread_hand_mismatches `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pairs of `overlaps` and `near` that are a threaded part on the axis of a tapped hole\nof its size but of the other hand: why they are no thread engagement. Absent when there\nare none.",
  "items": {
    "$ref": "#/$defs/ThreadHandMismatch"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
