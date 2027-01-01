{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_upgrade",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_upgrade.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_upgrade.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_upgrade.json)

## Native command JSON Schema

Places again by the current rule the slot connectors and fasteners the first placing rule placed, and sets right the fasteners held by a mount frame the wrong way round. Result: upgraded, count (and warnings and clashes when their fasteners touch). model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_upgrade"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_upgrade" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_upgrade"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places again by the current rule the slot connectors and fasteners the first placing rule placed, and sets right the fasteners held by a mount frame the wrong way round. Result: upgraded, count (and warnings and clashes when their fasteners touch). model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_upgrade\"}.",
  "examples": [
    {
      "cmd": "build_upgrade"
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_upgrade"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "build_upgrade",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed (records without `rule: 2`), placed by the current one (*Where a connector goes* below), and the fasteners of the current rule held by a mount frame the wrong way round, set right; undo step `Place connectors by the current rule`, none when nothing changes. Then the fasteners of a connector of the current rule that sit on a face frame its source lists hole frames for go into the holes ([A connector's fasteners in its holes](#a-connectors-fasteners-in-its-holes); undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning |

### BUILD: profile assemblies > Queries

**Where a connector goes**. Its first mate's frame slides
on profile `a`'s frame of the mate's kind that faces most into b (a
`slider` joint, flipped): at an L on b's side, towards b's farther end,
so that at every corner of a frame, the opposite and mirrored ones too,
the connector lies inside the frame. Along a slot its corner seats where
b's face towards a crosses that slot (a's end on b's side; at a shared
mitre b's inner face, half b's section further in), and its first mate
lies its distance from the second mate's face beyond that (`tx` an
expression of a's length when the end is a's end B). Its fasteners go
in its holes over slots, each entry's on its hole frames ([A connector's
fasteners in its holes](#a-connectors-fasteners-in-its-holes)), and get
`rigid` joints on their frames: a nut by its `slot` frame, **not
flipped** (the nut's frame and the connector's both point into the
profile, so the nut lies in the slot), a screw or a washer with its
shank into the profile and a `frame_override` `shift` that moves its
seat (a screw's head underside, a washer's face) back by the connector's
wall: the head bears on the wall's outer face, on a washer when there is
one. Held by its mount frame (an ISO screw's `shaft` frame
`seat`, z along the shank; a washer's `hole` frame, z out of its bearing
face; any mount frame's z points towards what the part goes on), it is
**not flipped** and the shift is along the frame's +z; a fastener without
mount frames is held by its design's origin (z out of the head), flipped,
and the shift is along its -z. The wall is measured on the
connector's own shape (`Kernel::segment_crossings`): segments along the
frame's -z, from half a millimetre in front of it, at eight points nine
tenths of the head's radius around the frame's origin (beside the hole),
the nearest exit of those that enter the material at the frame. A fastener whose library row the
design already holds as a source is taken from it without reading the
library. The records of such connectors and fasteners have `rule: 2`;
those without it are placed by the first rule (on a's side facing b's
own axis, a nut flipped, a screw's head on the profile's face), and
`build_upgrade` places them again: a connector only while it is where
the first rule put it (one moved along its slot stays), a fastener
only while its joint is as the first rule made it. It also sets right a
fastener of `rule: 2` held by a mount frame whose joint is flipped (its
shank out of the profile, its seat on the wall's far side): not flipped,
its shift's z negated, so
that its seat lies on the wall's outer face.

### BUILD: profile assemblies > Classes

- `build_remove`, `build_upgrade`, `build_end_cap`, `build_trim`,
  `build_panel_joint`, `add_casework`, `set_body_grain` and the queries are
  class `model`.

### BUILD: profile assemblies > A connector's fasteners in its holes

- `build_upgrade`'s last step: a connector of the current rule whose
  fasteners sit on a face frame that its source lists hole frames for
  (one in the middle of the face) gets them in the holes as
  `build_connect` puts them; the old ones are removed, the connector
  stays where it is and its record's `adds` lists the new ones. Undo step
  `Put connectors' fasteners in their holes`; `upgraded` lists the
  connectors and their new fasteners. A second upgrade changes nothing.

### BUILD: profile assemblies > A connector's side and slot: Flip and Slot

The record keeps them (`connector_flip`, written only when true;
`connector_slot`, the number chosen, written only when one was), so a save
and reopen and `build_upgrade` leave the connector where it is.
`build_parts` gives a connector's `flip` from its record (another part's:
its `end_b` first), so `build_edit` with the opposite turns it and turns it
back.

Code: `core/model-build/src/connect.rs` (`SlotChoice`, `plan_connects`,
`plan_connect_by`, `edit_connector`, `make_connector`),
`core/model-build/src/place.rs` (`EditInput::slot`),
`core/model/src/build/mod.rs` (`BuildRecord::connector_flip`,
`connector_slot`), `core/model-api/src/build.rs` (the preview's fields).
Test: `core/model-tests/build-frames/src/connector_side_slot_tests.rs`
(a bracket with a side wall at an L of coincident ends and at a butt in
both orders; Flip, Flip again and undo, and `build_parts`' `flip` with
each; Slot 1, Slot 2 and Each on a side of two slots; eleven slots by
number; an edited connector through a save, a reopen and `build_upgrade`;
a nut that stays on its connector's frame when it flips; a bracket's nuts
and screws in its holes over the slots, placed anew when Flip and Slot
move it, and back with an undo).

### A sketch's region as a profile's section > Connector fasteners kept clear

Which commands check, and what:

- the fasteners put into holes on opening: `build_upgrade`'s last step.

- **Where it is kept.** In the joints of the hole's nut, screw and
  washer: a `shift` along x in the `frame_override` of side `b`, the
  connector's hole frame. A recompute, a save and a reopen and
  `build_upgrade` leave it as it is; `flip` and `slot` work it out anew.
