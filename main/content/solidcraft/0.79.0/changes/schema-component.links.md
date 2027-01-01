{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.links — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-component.links.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.links.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"ComponentRef": {"description": "A component's id (a number) or its name.", "type": ["number", "string"]}} ` |
| ` /description ` | `` "`component.links` takes no parameters." `` | ` "List the linked components, or find the design file one component is made in." ` |
| ` /properties ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "component": {
    "$ref": "#/$defs/ComponentRef",
    "description": "Only the design file this component, by id or name, is made in. A linked component gives\nits own link. A component that a linked design keeps inside it gives the file of the\ndesign it is linked to there, at any depth, or of the design that holds it when it is no\nlink there; `path` is then relative to this design, and `changed` is null. Any other\ncomponent gives no link. Default: every linked component."
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
