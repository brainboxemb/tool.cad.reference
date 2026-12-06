{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "document.metadata.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-document.metadata.set.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/document.metadata.set.md)

[Current command](../commands/document.metadata.set.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"key and value, or values: {key: value, …} (all or nothing, one undo step). SolidCraft's keys, the ones document.metadata's properties lists, take text (\"\" or null removes); another tool's data goes under its reverse-DNS key such as com.example.tool (an object; null removes) → metadata, changed: [keys]"
```

**0.56.0**

```json
"key and value, or values: {key: value, …} (all or nothing, one undo step). SolidCraft's keys, the ones document.metadata's properties lists, take text (\"\" or null removes); cache_level takes 1..9, how hard every save of this design compresses its saved model (1 fastest, 9 smallest; null: the default); part_number_expression takes a text expression the part number follows as parameters change (\"'STRIP-' + number(k, 0)\", or a text parameter's name; a part_number set as text ends it); another tool's data goes under its reverse-DNS key such as com.example.tool (an object; null removes) → metadata, changed: [keys]"
```

Native metadata comparison only; runtime compatibility is not verified.
