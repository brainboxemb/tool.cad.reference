{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "shaft_spline.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-shaft_spline.insert.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/shaft_spline.insert.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "shaft_spline",
  "id": "shaft_spline.insert",
  "label": "Shaft Spline",
  "panel": "CREATE",
  "params": "Adds one Shaft Spline feature. Each number is a number or an expression (lengths in the design's unit, angles in degrees). shaft_face?: [x,y,z] a point on the outside of a shaft to cut the spline into; bore_face?: [x,y,z] a point on a bore to cut the hub's spline into (with a face picked, make is not needed and hub_diameter is refused); shaft_start?, bore_start?: [x,y,z] a point on the face the teeth start from (the part's end, a shoulder, a chamfer): they start at the end of the round face nearest it and run into the face for length (left out: the end nearest shaft_face or bore_face; each only with its face); type: involute|straight|serration; teeth (3..2000 involute, 2..2000 otherwise); length: at least 0.001 mm; make?: shaft|hub|both (default shaft; with no face picked); hub_diameter?: the outside of a new hub (required with a new hub, refused otherwise); with shaft_face, the size may be left out (module for involute, major_diameter otherwise): the spline then takes the shaft's own diameter, and with the size given the shaft is turned down or built up to it; involute: module, pressure_angle? (deg, default 30), addendum?, dedendum?, root_fillet?, profile_shift?, hub_addendum? (modules; defaults 0.5, 0.85, 0.4, 0, 0.5), thinning? (default 0), side_clearance (both sides on the pitch circle), tip_clearance, form_clearance? (default 0), hub_root_round? (default 0); straight and serration: major_diameter, minor_diameter, tooth_width (straight) | flank_angle? (serration, deg, default 90), root_round? (default 0), tip_corner?: plain|chamfered|rounded (default plain) with tip_size, side_clearance (each side, square to the flanks), major_clearance, minor_clearance, hub_root_round?, hub_tip_round? (default 0); master_spline?: none|tooth_out|wide_tooth (default none) with master_angle? (deg from angle 0, -360..360, default 0, refused without a master spline; the whole spline turns to put the master spline exactly there); cutter_diameter?: each tooth space cut into a picked shaft ends in the cutter's curve (without it the spaces end square); end_chamfer?: a chamfer on the ends of the shaft's teeth, this far along the shaft (alone: at 45 degrees, as far in from the major diameter), with end_chamfer_distance2? (how far in from the major diameter) or end_chamfer_angle? (deg to the shaft's surface, above 0 and below 90), not both; entry_chamfer?, entry_chamfer_distance2?, entry_chamfer_angle?: the same where the teeth run out of the hub's bore, out from the tops of the hub's teeth (on a picked face: on the end the teeth start from, and on the far end where the teeth run the whole face; on a new part: on both ends; each cut by the spline, so it is made again when the size or the teeth change; default none; a second distance or an angle only with its chamfer); name? → the feature, the bodies, the diameters, clearances, turning play (deg) and positions",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
