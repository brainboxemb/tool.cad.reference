{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.living_hinge — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.living_hinge.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.living_hinge.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "living_hinge",
  "id": "solid.living_hinge",
  "label": "Living Hinge",
  "panel": "",
  "params": "slot_length: expr (a slot's length tip to tip, as cut); bridge: expr (the material between two slots in one row); row_spacing: expr (center line to center line between rows); slot_width?: expr (the cut's width, about a laser's kerf; default 0.2 mm); angle?: expr (the slots' direction, which is the bend axis, from the sketch's X axis; default: along the area's longer side, 0 or 90 deg, stored in the feature); anchor?: [x,y,z] (a slot's center, projected onto the sketch plane; default: the pattern centered on the area); clip?: run_out|shorten|whole (slots the edges cross: every other row runs out through the plate's edge and the rest are shortened; all shortened, leaving a solid border; or only whole slots; default run_out); margin?: expr (the least material between a slot's end and every edge of the area and its keep-outs; default 0); sketch?: id|name (default: active or last sketch; its closed profiles hold the area: a loop inside another is a keep-out); profiles?: as solid.extrude; targets?: [body] (the plate; default: the one body with a face in the sketch's plane under the area, found when the feature is made and stored in it); target_features?: [id|name] (upstream features whose live bodies are targeted dynamically alongside targets). Cuts through the plate, at most 500 slots in one operation (more are refused with their count). Not for sheet metal yet. The faces cut have no stable names yet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Living Hinge",
      "tab": "Model"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
