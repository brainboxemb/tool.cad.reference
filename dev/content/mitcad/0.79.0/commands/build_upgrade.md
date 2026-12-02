{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "build_upgrade",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/build_upgrade.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/build_upgrade.json)

BUILD: profile assemblies \> Commands

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/build_upgrade.json)

## Native command JSON Schema

Places again by the current rule the slot connectors and fasteners the first placing rule placed, and sets right the fasteners held by a mount frame the wrong way round. Result: upgraded, count. model\_reference \{"section": "BUILD: profile assemblies"\} (its Commands and Placement). Its reference: model\_reference \{"command": "build\_upgrade"\}.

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
  "description": "Places again by the current rule the slot connectors and fasteners the first placing rule placed, and sets right the fasteners held by a mount frame the wrong way round. Result: upgraded, count. model_reference {\"section\": \"BUILD: profile assemblies\"} (its Commands and Placement). Its reference: model_reference {\"command\": \"build_upgrade\"}.",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed, placed by the current one (*Where a connector goes*, mitcad#1115), and the fasteners of the current rule held by a mount frame the wrong way round, set right (mitcad#2001); undo step `Place connectors by the current rule`, none when nothing changes. The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning (mitcad#1151) |

### BUILD: profile assemblies > Queries

**Where a connector goes** (mitcad#1115). Its first mate's frame slides
on profile `a`'s frame of the mate's kind that faces most into b (a
`slider` joint, flipped): at an L on b's side, towards b's farther end,
so that at every corner of a frame, the opposite and mirrored ones too,
the connector lies inside the frame. Along a slot its corner seats where
b's face towards a crosses that slot (a's end on b's side; at a shared
mitre b's inner face, half b's section further in), and its first mate
lies its distance from the second mate's face beyond that (`tx` an
expression of a's length when the end is a's end B). Its fasteners get
`rigid` joints on their frames: a nut by its `slot` frame, **not
flipped** (the nut's frame and the connector's both point into the
profile, so the nut lies in the slot), a screw or a washer with its
shank into the profile and a `frame_override` `shift` that moves its
seat (a screw's head underside, a washer's face) back by the connector's
wall: the head bears on the wall's outer face, on a washer when there is
one (mitcad#2001). Held by its mount frame (an ISO screw's `shaft` frame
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
those without it were placed by the first rule (on a's side facing b's
own axis, a nut flipped, a screw's head on the profile's face), and
`build_upgrade` places them again: a connector only while it is where
the first rule put it (one moved along its slot since stays), a fastener
only while its joint is as the first rule made it. It also sets right a
fastener of `rule: 2` held by a mount frame whose joint is flipped, as
the rule placed it before mitcad#2001 (its shank out of the profile, its
seat on the wall's far side): not flipped, its shift's z negated, so
that its seat lies on the wall's outer face.
