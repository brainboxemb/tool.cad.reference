{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "motion.interference — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-motion.interference.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.interference.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Against ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PartList"}, {"enum": ["*"], "type": "string"}]} ` |
| ` /$defs/ExcludeRef ` | **Not present** | ` {"description": "An occurrence id or name, or a placed body name.", "type": ["number", "string"]} ` |
| ` /$defs/PartList/description ` | ` "Occurrences, each by id (a number) or name; not the root." ` | ` "Occurrences by id or name, or 0 or root for the top-level bodies." ` |
| ` /$defs/PartRef ` | ` {"description": "An occurrence's id (a number) or its name.", "type": ["number", "string"]} ` | **Not present** |
| ` /properties/against/anyOf ` | ` [{"$ref": "#/$defs/PartList"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/Against"}, {"type": "null"}] ` |
| ` /properties/against/description ` | `` "The parts that must be missed: each of `occurrences` is checked only against these.\nDefault (or `null`): none." `` | `` "Check the selected occurrences against these parts, or \"*\" for the rest of the design.\nDefault (or `null`): none." `` |
| ` /properties/exclude_pairs/description ` | `` "Pairs left out, such as a pin in its hole: `[a, b]`, each an occurrence's id or name; a\npair of bodies is left out when one is under `a` and the other under `b`. Default: none." `` | `` "Pairs left out: `[a, b]`, each an occurrence id or name (all bodies under it)\nor a placed body name. Occurrence names take precedence. Default: none." `` |
| ` /properties/exclude_pairs/items/items/$ref ` | ` "#/$defs/PartRef" ` | ` "#/$defs/ExcludeRef" ` |
| ` /properties/samples/description ` | ` "How many samples, from 2 to 1000 (rounded). Default: the study's steps + 1." ` | `` "How many samples, from 2 to 1000 (rounded). Default: the study's steps + 1, at most\n1000. With fewer than the study's steps + 1, however long it is, not every step is\nchecked (the reply's `note`)." `` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CollidingPair/properties/depth_mm/description ` | ` "How far into each other they go at most, in mm: an estimate from points of the bodies'\ncontact meshes, not exact." ` | ` "The greatest certified lower bound on penetration over the checked samples, in mm: 0 where\na face has no depth bound and the exact shared volume alone found the overlap." ` |
| ` /$defs/DeclaredPair ` | See value pair 2 | See value pair 2 |
| ` /properties/intended ` | See value pair 3 | See value pair 3 |
| ` /properties/note ` | **Not present** | `` {"description": "Present when the study is played at fewer poses than its steps + 1 (`samples`, at most\n1000): how many, so not every step is checked, also when `clear`.", "type": ["string", "null"]} `` |

#### Value pair 2: ` /$defs/DeclaredPair `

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

#### Value pair 3: ` /properties/intended `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pairs of bodies declared intended, for the session (`inspect.interference`'s\n`exclude_pairs` with a reason) or saved in the design (`assembly.intended_contact.add`):\nnot checked, so they are never a collision. Absent when none.",
  "items": {
    "$ref": "#/$defs/DeclaredPair"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
