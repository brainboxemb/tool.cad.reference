{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "browser.visibility — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-browser.visibility.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/browser.visibility.md)

[Current command](../commands/browser.visibility.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/unisolate/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/unisolate/description `

**0.50.0**

```json
"With `visible: true` and no target: put back what the Isolates since the last Unisolate\nhid, leaving changes made since alone; with none in effect, show everything. Default:\nfalse."
```

**0.52.0**

```json
"With `visible: true` and no target: put back what the Isolates since the last Unisolate\nhid, leaving changes made since alone; with none in effect, show every body and placement\n(as `folder: bodies`), leaving sketches, construction items and joints as they are.\nDefault: false."
```

Native metadata comparison only; runtime compatibility is not verified.
