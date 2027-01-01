{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.extract — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-component.extract.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.extract.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/structure ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/structure `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "default": null,
  "description": "Keep the component's own subcomponents as components inside it (a linked subassembly).\nDefault: false: every body goes into the one linked component. With true the reply names\nno `copies`, which `component.replace_with_link` can't link to such a link.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
