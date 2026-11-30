{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.pattern.rectangular.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.pattern.rectangular.md)

[Current command](../commands/solid.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/PatternDistanceParam/enum ` | ` ["count_spacing", "count_extent", "spacing_extent"] ` | ` ["count_spacing", "count_extent", "spacing_extent", "count_list"] ` |
| ` /properties/body_name_template ` | **Not present** | ` {"default": null, "description": "Copy name template, e.g. Block {i}; copies count from 1, original unchanged.", "type": ["string", "null"]} ` |
| ` /properties/distance1/description ` | See value pair 3 | See value pair 3 |
| ` /properties/join ` | See value pair 4 | See value pair 4 |
| ` /properties/spacing_list1 ` | See value pair 5 | See value pair 5 |
| ` /properties/spacing_list2 ` | **Not present** | `` {"description": "As `spacing_list1`, along the second direction.", "items": {"$ref": "#/$defs/LengthExpr"}, "type": ["array", "null"]} `` |

#### Value pair 3: ` /properties/distance1/description `

**0.50.0**

```json
"What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end)."
```

**0.52.0**

```json
"What sets the first direction's copies: `count_spacing` (the default: `count1` and\n`spacing1`), `count_extent` (`count1` and `extent1`; the spacing is the extent divided by\none less than the count) or `spacing_extent` (`spacing1` and `extent1`; as many copies as\nfit, none past the extent's end) or `count_list` (`count1` and `spacing_list1`)."
```

#### Value pair 4: ` /properties/join `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Join the bodies copied from and their copies where they touch or overlap, so a part\npatterned from one piece is one body at any count; copies that touch nothing stay bodies of\ntheir own (#21625). Default: false, every copy a body of its own.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 5: ` /properties/spacing_list1 `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "`count_list`: the gaps between neighbours along the first direction, each greater than\nzero, used in turn and from the start again: `[10, 20, 30]` with a count of 5 puts the\ncopies at 10, 30, 60 and 70. Centred, the list runs out from the original on both sides.",
  "items": {
    "$ref": "#/$defs/LengthExpr"
  },
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
