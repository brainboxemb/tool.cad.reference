{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "component.insert_design — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/registry-component.insert_design.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Registry fields

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.42.0**

```json
"path: a .sc design → a new component linked to it, holding its solid bodies as placed in that design and a copy of its design properties; name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file when available"
```

**0.43.0**

```json
"path: a .sc design → a new component linked to it, holding its solid bodies as placed in that design and a copy of its design properties; configuration?: a row name or id (null or omitted: the saved source state); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available"
```

Native metadata comparison only; runtime compatibility is not verified.
