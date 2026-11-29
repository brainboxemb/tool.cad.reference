{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.paste — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-appearance.paste.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.paste.md)

[Current command](../commands/appearance.paste.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | ` "bodies/faces/components: appearance.assign targets. Applies the copied look atomically in one undo step; no dialogs." ` | ` "bodies/faces/components: appearance.assign targets, and no look keys: the look is the one appearance.copy put in the clipboard. Applies it atomically in one undo step; no dialogs." ` |

Native metadata comparison only; runtime compatibility is not verified.
