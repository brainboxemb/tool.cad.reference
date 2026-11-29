{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.create — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-component.create.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.create.md)

[Current command](../commands/component.create.md)

## Registry fields

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.43.0**

```json
"name?, parent?: component id or name (default: the active one); parent_path?: exact parent placement; activate?: bool (default true); grounded?: bool (default: true for the design's first part, false otherwise)"
```

**0.45.0**

```json
"name?, parent?: component id or name (default: the active one); parent_path?: exact parent placement; activate?: bool (default true); grounded?: bool (default: true for the design's first part, false otherwise); bom_quantity?: what one placement means in a bill of materials (component.metadata.set's); virtual?: true, a component with no geometry (grease, paint, a label): listed in bills of materials with its quantity, never active (default activate false; true is refused), and nothing can be put in it"
```

Native metadata comparison only; runtime compatibility is not verified.
