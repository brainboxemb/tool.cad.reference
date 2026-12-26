{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.joint_plate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-frame.joint_plate.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.joint_plate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gusset",
  "id": "frame.joint_plate",
  "label": "Joint Plate",
  "panel": "",
  "params": "joints: [{face: {face:[x,y,z],body,index,path?} a planar face of a member, on the plate's side; members: [{body, reach?}] the 2–6 frame member bodies meeting there}] (1–64); reach: length along each member from the joint; fit_holes?: 1–60, fit each member's reach to that many holes instead; edges?: straight|arc (default straight); thickness: length; sides?: one|both (default one); cutback?: corner cut-back (default 0 mm); setback?: edge set-back (default 0 mm); lines?: none|one|two hole lines along each member (default none); pattern?: opposite|staggered (default opposite); hole_diameter? (default 22 mm), edge_distance? (default 30 mm), pitch? (default 60 mm), gauge? (default 55 mm), end_clearance? (default 30 mm): lengths. Members must be rectangular hollow sections. Makes `Joint plate`, `Joint plate (2)`… and a `Joint plate packer N` under each member whose face stops short of a plate; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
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
