{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "model.edges — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-model.edges.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.edges.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"IdOrName": {"description": "A feature's id (a number) or its name.", "type": ["number", "string"]}} ` |
| ` /properties/at ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/at `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/IdOrName"
    },
    {
      "type": "null"
    }
  ],
  "description": "A feature, by id or name: list the body as it was right after that feature, from the\nstate the history holds, without moving the history marker. Not past the history marker.\nDefault: the body at the history marker."
}
```

Native metadata comparison only; runtime compatibility is not verified.
