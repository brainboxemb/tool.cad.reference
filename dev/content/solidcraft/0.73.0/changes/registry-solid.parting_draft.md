{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.parting_draft — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.parting_draft.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.parting_draft.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "draft",
  "id": "solid.parting_draft",
  "label": "Parting Draft",
  "panel": "MODIFY",
  "params": "plane: XY|XZ|YZ|plane name|{origin?, normal} (the parting plane; each side is drafted away from it; a plane that misses the body is refused, one on a face of it (a flat-back pattern) drafts the whole body away from it); angle: expr; method?: enlarge|shrink (enlarge, the default, shown as \"Enlarge at parting line\": the outline at the parting line grows by H × tan(angle), H the taller side's height, so every wall keeps its size at the taller side's far end and a shorter feature's far end comes out oversize by (H − its height) × tan(angle); adds material. shrink, \"Shrink at far ends\": the walls keep their size at the parting line and get smaller toward the far ends; removes material. Faces left alone keep their drawn size); split?: bool (split the part into two bodies at the parting plane, one for each side; default false); body_names?: [name on the normal's side, name on the other side] (with split; default `<body> (pos)`, `<body> (neg)`); body? (default: the only body). Walls are planes along the plane's normal and cylinders and cones around it; tops and bottoms (planes facing along it), outside rounds the plane cuts through the middle (they already draw from the sand), holes and inside rounds it cuts through their axis or centre (left as drawn, the reply's `note` naming the features that may need a core), and faces that already lean away by the angle (and rounds tangent to two of them) are left alone; faces that have negative draft, leaning back toward the plane by more than 0.01° (undercuts), other holes and inside rounds that may need a core, and faces with less than the angle are refused, grouped by why and by the feature that made them, with what to do (a Fillet's rounds go after the draft). Pieces of walls the plane cuts are named `<face>#[F<n>:split:pos]` and `…:split:neg`; with split, each side's parting face is `F<n>:parting`. exclude?: [face picks] (Keep undrafted: faces left exactly as drawn, such as a cored bore; a kept face tangent to a drafted wall is refused). Replies with `faces`: the faces of the body before it by name, as `kept`, `drafted`, `kept_taper`, `natural_draft` and `left_alone`.",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Parting Draft",
      "tab": "Model"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
