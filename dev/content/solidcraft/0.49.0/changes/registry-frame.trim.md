{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "frame.trim — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-frame.trim.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.trim.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_trim",
  "id": "frame.trim",
  "label": "Trim/Extend",
  "panel": "MODIFY",
  "params": "members: [member…] (the members to trim or extend: each a member's body name, or {feature: the frame member feature (name or id), line: its line's id}); to: [target…] (or one target: what each member's end is trimmed or extended to: a member (its body name, or {member, side?: right|left|top|bottom of its profile; default the side the trimmed member meets}): a butt joint against that side, worked out from its line and profile so it follows edits; or {plane: XY|XZ|YZ|a construction plane|{origin, normal}|{face: [x,y,z]} a planar face}, or {plane_ref} a plane as the design saves it, as Edit Feature keeps it); end?: auto|start|end (which end of each member moves; default auto: for each target the end nearer it); gap?: length expr (the weld gap between each end and its target, default 0, at most 1 m). Each member's end that meets a target is rebuilt flat against it (a slanted face cuts it at a slant); a member keeps its body and name. Members changed by later features are refused as members or member targets; use a planar face target for a modified body. Every member must meet a target, and two targets may not move the same end. Returns the feature and the bodies it changed",
  "shortcut": null,
  "tab": "WELDMENTS"
}
```

Native metadata comparison only; runtime compatibility is not verified.
