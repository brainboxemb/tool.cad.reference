{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "appearance.assign — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-appearance.assign.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/appearance.assign.md)

[Current command](../commands/appearance.assign.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/appearance/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/appearance/description `

**0.53.0**

```json
"A library appearance's name or a starter recipe's name or stable `starter.*` id (see\n`appearance.library`). With `color` too, that colour under this name. A recipe that\nneeds refraction (the glass ones) is refused."
```

**0.54.1**

```json
"A library appearance's name or a starter recipe's name or stable `starter.*` id (see\n`appearance.library`). In the app, also a look's name or entry ID in the local library\nthe Appearance panel keeps; a name several of its looks share is refused. With `color`\ntoo, that colour under this name. A recipe that needs refraction (the glass ones) is\nrefused."
```

Native metadata comparison only; runtime compatibility is not verified.
