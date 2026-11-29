{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.remove_member — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-frame.remove_member.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.remove_member.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "frame.remove_member",
  "label": "Remove Tube",
  "panel": "",
  "params": "members: [{feature: id|name, line: the tube's line or pair id}] (1…1000, all of one Frame Member). Takes those tubes out as one undo step: a pair goes from the feature's pairs, a sketch line from its lines (the line stays in its sketch; a feature on every line of its sketch lists the others from then on), and the corner overrides that name a tube taken out go too. Taking out the last tube deletes the Frame Member. Returns the edited feature as frame.member does, or {deleted: the feature's name}",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
