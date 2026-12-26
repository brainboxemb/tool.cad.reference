{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "document.activate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-document.activate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.activate.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/background ` | See value pair 1 | See value pair 1 |
| ` /properties/note ` | **Not present** | `` {"description": "With `background`: why the design is not shown and what that means for the next commands.", "type": ["string", "null"]} `` |

#### Value pair 1: ` /properties/background `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "True when the window did not bring the design to the front: the in-app Assistant, with\nFollow tabs opened by the Assistant off, goes on with it in its background tab, where\ncommands that need the design on screen are refused. Left out when the design is shown.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
