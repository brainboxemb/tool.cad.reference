{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.find_limits — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-joint.find_limits.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.find_limits.md)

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
| ` /properties/exclude_pairs/description ` | `` "Pairs left out: `[a, b]`, each an occurrence's id or name; a pair of bodies is left out\nwhen one is under `a` and the other under `b`. Default: none." `` | `` "Pairs left out: `[a, b]`, each an occurrence id or name (all bodies under it)\nor a placed body name. Occurrence names take precedence. Default: none." `` |
| ` /properties/exclude_pairs/items/items/$ref ` | ` "#/$defs/PartRef" ` | ` "#/$defs/ExcludeRef" ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DeclaredPair ` | See value pair 1 | See value pair 1 |
| ` /$defs/Overlap/properties/depth_mm/description ` | ` "How deep (mm)." ` | ` "How deep (mm): the certified lower bound, 0 for a part with no depth bound (such as an\noffset face) that shares volume with the other." ` |
| ` /properties/intended ` | See value pair 3 | See value pair 3 |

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

#### Value pair 3: ` /properties/intended `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Pairs of bodies declared intended, for the session (`inspect.interference`'s\n`exclude_pairs` with a reason) or saved in the design (`assembly.intended_contact.add`):\nnot checked, so they never stop the search. Absent when none.",
  "items": {
    "$ref": "#/$defs/DeclaredPair"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
