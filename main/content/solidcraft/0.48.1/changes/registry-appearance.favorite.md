{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "appearance.favorite — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-appearance.favorite.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/appearance.favorite.md)

[Current command](../commands/appearance.favorite.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | ` "look: appearance.assign look; favorite: bool → validated look and preference request; UI library preference only, no document change or dialogs." ` | ` "look: appearance.assign look keys (appearance, or color/name/opacity/pbr); favorite: true to mark, false to unmark → the validated look and the preference; UI library preference only, no document change or dialogs." ` |

Native metadata comparison only; runtime compatibility is not verified.
