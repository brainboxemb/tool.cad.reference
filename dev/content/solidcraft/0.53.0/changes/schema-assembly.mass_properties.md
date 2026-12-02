{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "assembly.mass_properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-assembly.mass_properties.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/assembly.mass_properties.md)

[Current command](../commands/assembly.mass_properties.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "every_placement": {
    "default": null,
    "description": "List an occurrence inside a subassembly that is placed more than once at each of its\nplacements, by its `path`, so the subassembly weighs what it holds wherever it is placed.\nDefault: false: such an occurrence is listed at the subassembly's first placement only,\nand a warning says so.",
    "type": [
      "boolean",
      "null"
    ]
  }
}
```

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/occurrences/description ` | ` "Every occurrence, the design's own bodies (0) first, then by occurrence id." ` | `` "Every occurrence, the design's own bodies (0) first, then by occurrence id. With\n`every_placement`, the further placements of the occurrences inside a component that is\nplaced more than once follow, each with its `path`." `` |

Native metadata comparison only; runtime compatibility is not verified.
