{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.pull — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.pull.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.pull.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "form.prototype.pull",
  "label": "Pull Form onto Body",
  "panel": "",
  "params": "body: target body; faces?: its face indices (all); vertices?: Form point ids (all); points?: surface|control; offset?: mm off the target's material (0), negative puts the Form that deep into it; direction?: \"normal\" or [x,y,z], move along that line either way to the nearest crossing (default: the nearest target point); max_distance?: mm, points that would land farther from where they are stay; clearance?: bool (true), raise the points where the evaluated Form between them does not keep the offset. Of symmetry partners the one nearest the target is pulled, the others follow. With a direction a picked face behind another face of the body is not reached; without one each point goes to the nearest point of the picked faces, whatever lies between. The reply's pull gives the skipped points with reasons and clearance: reached is true only when the offset is proved for the whole part the pull moves, rest judges the other part. One undoable edit, no reference association.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
