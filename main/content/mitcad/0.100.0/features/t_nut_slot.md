{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "t_nut_slot",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/t_nut_slot.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/t_nut_slot.json)

Feature definitions \> t\_nut\_slot

## Native reference text

### t_nut_slot

T-Nut Slot: the screw-and-nut joint of laser sheet, beside Mortise and
Tenon's tab and slot (`core/model/src/features/t_nut_slot.rs`).

```json
{"cmd": "add_feature","def":{"type":"t_nut_slot","body":"F7.b0","face":"F7:side1",
 "mating_body":"F8.b0","screw_diameter":3,"slot_length":12,"nut_width":5.5,
 "nut_thickness":2.4,"nut_distance":6}}
```

From the planar end face `face` of `body`, both through the plate's
thickness:

- a slot `screw_diameter` plus the `clearance` (default 0.1 mm) on each side
  wide and `slot_length` deep;
- a pocket across it, `nut_width` plus the clearance on each side wide and
  `nut_thickness` plus the clearance on each side deep, its near side
  `nut_distance` from the face;
- in `mating_body` (optional), the screw's hole: a cylinder of the slot's
  width along the face's normal through that plate.

The face's axes are Mortise and Tenon's (x along its longest straight
edge). `count` slots (default 1) lie in the middles of equal shares of the
face's length.

Refused in words: a face that is not planar; "the nut must be wider than the
screw"; "the nut's pocket reaches past the slot's end: make the slot
longer"; slots that do not fit along the face.

In the application, T-Nut Slot is offered for laser sheet only
([sheet_process](#sheet_process)).
