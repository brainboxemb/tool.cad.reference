{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "frame.gusset — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-frame.gusset.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.gusset.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gusset",
  "id": "frame.gusset",
  "label": "Gusset",
  "panel": "CREATE",
  "params": "supports: exactly two {face:[x,y,z],body,index,path?} planar face picks in world mm; leg1, leg2, thickness: lengths in design units or parameter expressions; relief?: inside-corner setback along each leg (default 0); clip?: equal-distance clipping at both outer tips (default 0: triangle); offset?: signed distance along the joint from the centre of the faces' overlapping span (default 0); placement?: center|positive|negative (default center). Ordered outward support normals define the positive joint/thickness direction by their cross product. Contact strips must fit entirely on both finite faces. Creates a separate body, named `Gusset`, `Gusset (2)`… unless body_name is given; does not join, drill or add a weld. Common name/body_name fields supported.",
  "shortcut": null,
  "tab": "WELDMENTS"
}
```

Native metadata comparison only; runtime compatibility is not verified.
