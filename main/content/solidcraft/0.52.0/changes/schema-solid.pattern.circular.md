{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.pattern.circular.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.pattern.circular.md)

[Current command](../commands/solid.pattern.circular.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/body_name_template ` | **Not present** | ` {"default": null, "description": "Copy name template, e.g. Block {i}; copies count from 1, original unchanged.", "type": ["string", "null"]} ` |
| ` /properties/join ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/join `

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

Native metadata comparison only; runtime compatibility is not verified.
