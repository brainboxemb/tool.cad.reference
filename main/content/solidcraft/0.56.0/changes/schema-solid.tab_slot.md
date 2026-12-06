{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.tab_slot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.tab_slot.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.tab_slot.md)

[Current command](../commands/solid.tab_slot.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/DogboneSideParam ` | **Not present** | ` {"description": "T-bone style only: which wall at each corner a relief bites, longer (the default; alias long) or shorter (alias short). Matching ignores case.", "enum": ["longer", "long", "shorter", "short"], "type": "string"} ` |
| ` /$defs/TabSlotReliefParam ` | See value pair 2 | See value pair 2 |
| ` /properties/bit_diameter ` | See value pair 3 | See value pair 3 |
| ` /properties/relief ` | See value pair 4 | See value pair 4 |
| ` /properties/relief_side ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DogboneSideParam"}, {"type": "null"}], "description": "T-bone relief only: which wall at each corner a relief bites. Default: longer."} ` |
| ` /properties/relief_tab_roots ` | **Not present** | `` {"default": null, "description": "Also relieve each tab's two roots on the tab plate. Only with a `relief`. Default: true.", "type": ["boolean", "null"]} `` |

#### Value pair 2: ` /$defs/TabSlotReliefParam `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "The router relief cut at the joint's inside corners, so a router bit's round leaves room for the square tab: none (the default), a laser joint as before; dogbone, a round across each corner (Dogbone's normal style); or tbone (alias t_bone), a round into one wall of each corner (`relief_side`). Needs `bit_diameter`. Matching ignores case.",
  "enum": [
    "none",
    "dogbone",
    "tbone",
    "t_bone"
  ],
  "type": "string"
}
```

#### Value pair 3: ` /properties/bit_diameter `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "The router bit's diameter, more than 0: each relief is a round of this size. Needed with a\n`relief`, refused without one. A slot the bit is wider than is left out (`bit_too_wide`),\nas is one whose corner reliefs meet along a wall (`reliefs_meet`)."
}
```

#### Value pair 4: ` /properties/relief `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/TabSlotReliefParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "The router relief at the joint's inside corners: the slots' four corners and, with\n`relief_tab_roots`, each tab's two roots on the tab plate. Default: none (a laser joint)."
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/TabSlotLeftOutResult/properties/reason/description ` | `` "The reason id (`too_short`, `spacing_too_small`, `at_edge`, `over_hole`, ...)." `` | `` "The reason id (`too_short`, `spacing_too_small`, `at_edge`, `over_hole`, `bit_too_wide`,\n`reliefs_meet`, ...)." `` |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
