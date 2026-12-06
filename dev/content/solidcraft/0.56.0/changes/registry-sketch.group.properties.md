{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.group.properties — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.group.properties.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.group.properties.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_group",
  "id": "sketch.group.properties",
  "label": "Group Properties",
  "panel": "",
  "params": "group: id; scale?: fixed|free; name? (empty removes it); add?: [curve ids]; remove?: [member ids]; show_constraints?: bool (draw the constraints and dimensions the group holds while it is closed, faded; default as it is, and hidden on a new group). Captures the group's shape again from where its curves are now; held constraints no longer inside it are released as Ungroup releases them (`dropped` lists those removed). Refused while the group is open (sketch.group.open), except show_constraints given alone, which changes nothing else. Returns as sketch.group.make",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
