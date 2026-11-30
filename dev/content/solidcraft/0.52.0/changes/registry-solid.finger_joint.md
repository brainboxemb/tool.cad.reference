{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.finger_joint — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-solid.finger_joint.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.finger_joint.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "finger_joint",
  "id": "solid.finger_joint",
  "label": "Finger Joint",
  "panel": "MODIFY",
  "params": "bodies?: [2 to 32 body names] (default: selected plates, in selection order; the first plate is joined to each later plate in order; failed pairs are unchanged and reported); count?: integer 1…64 (default 3; creates 2 × count + 1 segments along the joint line); clearance?: length expr (each cut expands by half the clearance on each side along and across the joint; default 0 mm; less than a finger width); inverted?: bool (default false; starts with a tab instead of a slot without changing which plate supplies tabs); edge_offset?: length expr (default 0 mm; adds this length to each end segment and divides the remainder equally among the other segments); name?",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
