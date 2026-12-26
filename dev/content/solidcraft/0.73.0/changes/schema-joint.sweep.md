{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.sweep.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.sweep.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Against ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PartList"}, {"enum": ["*"], "type": "string"}]} ` |
| ` /$defs/ExcludeRef ` | **Not present** | ` {"description": "An occurrence id or name, or a placed body name.", "type": ["number", "string"]} ` |
| ` /$defs/PartList ` | **Not present** | ` {"description": "Occurrences by id or name, or 0 or root for the top-level bodies.", "items": {"type": ["number", "string"]}, "maxItems": 10000, "type": "array"} ` |
| ` /properties/against/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/Against"}, {"type": "null"}] ` |
| ` /properties/against/description ` | `` "The parts that stay: each of `occurrences` is checked only against these." `` | ` "Check the selected occurrences against these parts, or \"*\" for the rest of the design." ` |
| ` /properties/against/items ` | ` {"$ref": "#/$defs/PartRef"} ` | **Not present** |
| ` /properties/against/type ` | ` ["array", "null"] ` | **Not present** |
| ` /properties/exclude_pairs/description ` | `` "Pairs left out, such as a pin in its hole: `[a, b]`, each an occurrence's id or name; a\npair of bodies is left out when one is under `a` and the other under `b`. Default: none." `` | `` "Pairs left out: `[a, b]`, each an occurrence id or name (all bodies under it)\nor a placed body name. Occurrence names take precedence. Default: none." `` |
| ` /properties/exclude_pairs/items/items/$ref ` | ` "#/$defs/PartRef" ` | ` "#/$defs/ExcludeRef" ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DeclaredPair ` | See value pair 1 | See value pair 1 |
| ` /properties/budget_ran_out/description ` | See value pair 2 | See value pair 2 |
| ` /properties/intended ` | See value pair 3 | See value pair 3 |
| ` /properties/turning_in_place ` | See value pair 4 | See value pair 4 |
| ` /required ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/DeclaredPair `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A pair of bodies declared intended (#32248): left out of a check, with why.",
  "properties": {
    "a": {
      "type": "string"
    },
    "b": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "description": "Why the two are meant to meet, as declared.",
      "type": "string"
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

#### Value pair 2: ` /properties/budget_ran_out/description `

**0.61.0**

```json
"Which: `time`, `samples`, `bisections` (the contact is reported but not refined to\n`refine`), `intersections` or `work`; `null`: none."
```

**0.73.0**

```json
"Which: `time`, `samples`, `bisections` (the contact is reported but not refined to\n`refine`), `intersections` or `work`; `null`: none. With any stop (a contact, a limit, a\nloop or none), `time`, `samples`, `intersections` or `work` can also mean that a pair\ntouching at the start was not checked exactly, so it may go in before that stop."
```

#### Value pair 3: ` /properties/intended `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Pairs of bodies declared intended, for the session (`inspect.interference`'s\n`exclude_pairs` with a reason) or saved in the design (`assembly.intended_contact.add`):\nnot checked, so they never stop the sweep. Absent when none.",
  "items": {
    "$ref": "#/$defs/DeclaredPair"
  },
  "type": "array"
}
```

#### Value pair 4: ` /properties/turning_in_place `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Pairs of `touching_at_start` with bodies that only turned about their own axis of\nrevolution, such as a shaft in its bearing: those bodies were not measured, as such a turn\ncannot take them further into each other.",
  "items": {
    "items": {
      "type": "string"
    },
    "maxItems": 2,
    "minItems": 2,
    "type": "array"
  },
  "type": "array"
}
```

#### Value pair 5: ` /required `

**0.61.0**

```json
[
  "joint",
  "name",
  "index",
  "unit",
  "from",
  "to",
  "stopped_at",
  "stopped_by",
  "samples",
  "refine_mm",
  "gap_method",
  "gap_tolerance_mm",
  "pairs",
  "touching_at_start",
  "touching_parts",
  "budget_s",
  "budget_exceeded",
  "budget_ran_out",
  "applied"
]
```

**0.73.0**

```json
[
  "joint",
  "name",
  "index",
  "unit",
  "from",
  "to",
  "stopped_at",
  "stopped_by",
  "samples",
  "refine_mm",
  "gap_method",
  "gap_tolerance_mm",
  "pairs",
  "touching_at_start",
  "touching_parts",
  "turning_in_place",
  "budget_s",
  "budget_exceeded",
  "budget_ran_out",
  "applied"
]
```

Native metadata comparison only; runtime compatibility is not verified.
