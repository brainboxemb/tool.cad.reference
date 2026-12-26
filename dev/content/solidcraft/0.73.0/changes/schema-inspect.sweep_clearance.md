{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.sweep_clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.sweep_clearance.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.sweep_clearance.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/bodies ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/bodies `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/StringList"
    },
    {
      "type": "null"
    }
  ],
  "description": "The bodies of the occurrence that are checked, by name, or occurrences inside it: the rest\nof it moves with them and is neither checked nor an `against` body. Default: every body of\nthe occurrence. A few bodies of a large moving occurrence cost far fewer pairs and boxes."
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DeclaredPair ` | See value pair 1 | See value pair 1 |
| ` /$defs/SweepPair/properties/from ` | See value pair 2 | See value pair 2 |
| ` /$defs/SweepPair/properties/to ` | **Not present** | `` {"description": "The point on `b` that is nearest to `from`, in world coordinates.", "items": {"format": "double", "type": "number"}, "maxItems": 3, "minItems": 3, "type": ["array", "null"]} `` |
| ` /properties/intended ` | See value pair 4 | See value pair 4 |
| ` /properties/not_checked ` | **Not present** | `` {"description": "The bodies of the moving occurrence that `bodies` left out: they move with it, but none\nof their pairs was tested. Absent when `bodies` is not given or names them all.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/sampling ` | **Not present** | ` {"description": "What was measured, always the same in kind: only the positions tried (how many, at most\nhow far apart), so a closer pass between two positions is not ruled out.", "type": "string"} ` |
| ` /required ` | ` ["pairs", "steps", "pairs_tested", "pairs_culled", "measurements", "elapsed_ms"] ` | ` ["pairs", "steps", "pairs_tested", "pairs_culled", "measurements", "elapsed_ms", "sampling"] ` |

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

#### Value pair 2: ` /$defs/SweepPair/properties/from `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where the two bodies are nearest at `at`: the point on `a`, in world coordinates (as\n`inspect.clearance`'s `near[].from`). Absent when they overlap there or it is not known.",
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
}
```

#### Value pair 4: ` /properties/intended `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The pairs declared intended, for the session (`inspect.interference`'s `exclude_pairs`\nwith a reason) or saved in the design (`assembly.intended_contact.add`): not tested.\nAbsent when none.",
  "items": {
    "$ref": "#/$defs/DeclaredPair"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
