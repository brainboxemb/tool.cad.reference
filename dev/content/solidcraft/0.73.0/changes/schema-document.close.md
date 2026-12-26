{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "document.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-document.close.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.close.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | ` "Close the active clean design tab without discarding unsaved changes." ` | `` "Close the active design tab. Unsaved changes are refused unless `discard` is `true`." `` |
| ` /properties/discard ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/discard `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "`true` closes the design even with unsaved changes and throws them away: they cannot be\nrecovered (for example an edited read-only design, or an import never saved). The window's\nAssistant asks the user first. Default `false`: a design with unsaved changes is refused.",
  "type": [
    "boolean",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
