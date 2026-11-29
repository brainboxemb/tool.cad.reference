{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.view.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-tab.view.open.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/tab.view.open.md)

[Current command](../commands/tab.view.open.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"kind?: model|sketch|sheet|render|animation (default: the active view's kind); subject?: the sketch or sheet id; reuse?: bool (default: true with a subject) → the request, id: the view now shown; the window opens a sub-tab of the shown design; never edits the design or opens a dialog"
```

**0.48.1**

```json
"kind?: model|sheet|render|animation (default: the active view's kind); subject?: encoded drawing id / encoded sheet id (legacy bare sheet id when unambiguous); reuse?: bool (default: true with a subject, false opens another view); window?: id (default: last focused) → the request, id: the view now shown; the window opens a sub-tab of the shown design; never edits the design or opens a dialog"
```

Native metadata comparison only; runtime compatibility is not verified.
