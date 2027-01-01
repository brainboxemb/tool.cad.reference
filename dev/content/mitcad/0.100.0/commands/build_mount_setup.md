{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_setup",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_setup.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_setup.json)

Mount Component

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_setup.json)

## Native command JSON Schema

Gives a component of the design its mount setup for Mount Component: the flat face it lies on and its mount holes, picked on its bodies, stored as mount:\<name\> joint origins of the component (a face frame, and hole frames with their diameters). One undo step. Result: component, face (feature, name), holes (feature, name, diameter). Refusals in words: no bodies or only meshes, a face that is not flat, a hole not square to the face, a hole picked twice, a face name in use. The build\_mount\_holes query lists the face's holes. model\_reference \{"section": "Mount Component"\}. Its reference: model\_reference \{"command": "build\_mount\_setup"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_setup" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component (uid or name) |  |
| ` face ` | ` object ` | Yes | The flat face it lies on: \{"body", "face"\} of one of its bodies |  |
| ` holes ` | ` array ` of (` object `) | Yes | Its mount holes on that face: each a round edge (its rim, \{"body", "edge"\}) or a hole's face (\{"body", "face"\}) | minItems: ` 1 ` |
| ` name ` | ` string ` | No | The face frame's name; left out: base (the holes are hole\_1, hole\_2, ...) |  |


### Structure: ` holes `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_setup",
    "component": "Bracket",
    "face": {
      "body": "F2.b0",
      "face": "F2:bottom"
    },
    "holes": [
      {
        "body": "F2.b0",
        "face": "F3:side1"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a component of the design its mount setup for Mount Component: the flat face it lies on and its mount holes, picked on its bodies, stored as mount:<name> joint origins of the component (a face frame, and hole frames with their diameters). One undo step. Result: component, face (feature, name), holes (feature, name, diameter). Refusals in words: no bodies or only meshes, a face that is not flat, a hole not square to the face, a hole picked twice, a face name in use. The build_mount_holes query lists the face's holes. model_reference {\"section\": \"Mount Component\"}. Its reference: model_reference {\"command\": \"build_mount_setup\"}.",
  "examples": [
    {
      "cmd": "build_mount_setup",
      "component": "Bracket",
      "face": {
        "body": "F2.b0",
        "face": "F2:bottom"
      },
      "holes": [
        {
          "body": "F2.b0",
          "face": "F3:side1"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_mount_setup"
    },
    "component": {
      "description": "The component (uid or name)",
      "type": "string"
    },
    "face": {
      "description": "The flat face it lies on: {\"body\", \"face\"} of one of its bodies",
      "type": "object"
    },
    "holes": {
      "description": "Its mount holes on that face: each a round edge (its rim, {\"body\", \"edge\"}) or a hole's face ({\"body\", \"face\"})",
      "items": {
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "name": {
      "description": "The face frame's name; left out: base (the holes are hole_1, hole_2, ...)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component",
    "face",
    "holes"
  ],
  "title": "build_mount_setup",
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

Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_setup` | `component` (uid or name; the root by its name or `C0`), `face` (a flat face of its bodies), `holes` (round edges, hole faces or slots), `name` (the face frame's; `base` when left out) | `{component, face: {feature, name}, holes: [{feature, name, diameter}]}`; one undo step `Mount Setup of <name>` ([Mount setup](#mount-setup)) |

## Mount Component

| Query | Fields | Result |
|---|---|---|
| `build_mount_holes` | `component`, `face` (optional), `like` (optional, a hole pick) | `holes`: the round hole faces of the face whose axes cross it square and open on it, each once, with `centre` (the component's coordinates), `world` (where the component is first placed), `diameter`, `edge` (the rim on the face) and `face`; a slot once with `slot: true`, `face` one of its walls and no `edge`; with `like`, those of its diameter (within 0.01 mm): picking one hole offers all holes of its size. `count`; `setup` (whether the component has its mount setup: a face frame and a hole frame with a diameter); without `face` only `setup`, with no holes |
| `build_mount_preview` | `build_mount`'s fields; `setup` (`{face, holes}`: the picks `build_mount_setup` would take, for a component without its setup) | what `build_mount` would do, nothing changed: `component`, `name`, `target` and `target_name` (the component it goes on), `profile`, `side`, `from` and `offset` (null on a flat face), `on_face`, `holes_in`, `holes_in_assembly`, `holes_note`, `blocked` ([Mount Component on a flat face](#mount-component-on-a-flat-face)), `face`, `from_ends` (`{a, b}`: where the profile's end A and end B are), `lift`, `placement` (`origin`, `x`, `y`, `z` in the design), `holes` (each `frame`, `diameter`, `kind`, `size`, `drill`, `thread`, `depth`, `over_slot`, `at`, `screw_length`, `crossings`, `hardware`, `rivet_nut`, `existing`, `fit`), `warnings`; `moved` and `occurrence` for a component in the design; `copies` with `repeat` ([The preview](#the-preview)) |
| `build_mounts` | none | `mounts`: each mounted component with `component`, `name`, `occurrence`, `joint`, `adds`, `features`, `mount`, `out_of_date`, `message`, `hardware`, `set`, `operation`, `operation_kind`, `breaks_spacing`, `setup`, `component_features`, `copied`; `count` ([The mounts listed](#the-mounts-listed)) |

### Mount Component > Mount setup

`build_mount_setup` gives a component its mount face and holes, in the
format of [Mount frames](#mount-frames): a `face` mount frame and `hole`
mount frames with their `diameter` (`mount:<name>` joint origins):

```json
{"cmd": "build_mount_setup", "component": "Bracket",
 "face": {"body": "F3.b0", "face": "F3:bottom"},
 "holes": [{"body": "F3.b0", "edge": "E{...|...}"}, {"body": "F3.b0", "face": "F7:side(...)"}],
 "name": "base"}
```

- `face` is a flat face of the component's bodies (of a STEP assembly's
  too: each frame goes into the component whose body it is on); `holes`
  round edges (a rim) or hole faces (STEP B-spline cylinders count), each
  square to the face. A hole frame lies where the hole's axis meets the
  face, on the rim there when one is (else on a fixed frame), its z out of
  the component through the face as the face frame's; `name` (`base`
  when left out) names the face frame, the holes are `hole_1`, `hole_2`,
  ...

- **A slot is one hole.** `build_mount_setup` and `build_mount_holes` take
  a slot (an oblong hole: two half round walls of the same radius joined
  by two straight edges on the face) by any of its edges, its arcs or its
  straight edges, or by either half round wall. It is one hole at the
  slot's centre (halfway between its arcs' centres), its width as its
  `diameter`; the edges of one slot picked together count once (a slot
  is not "a mount hole picked twice"). A straight edge that is no slot's
  is refused as a hole that is not round.

- **Hidden frames.** The joint origins `build_mount_setup` makes and the
  construction points `build_mount` adds for the profile's holes are
  hidden as they are made (their light bulbs off, as `set_visibility`);
  points a mount reuses keep their setting.

- Refused in words, with nothing changed: a component without bodies or
  with meshes only (`... needs a model with a solid to be mounted: a STEP,
  IGES or BRep file or a MitCad design; a mesh (STL, OBJ, glTF, 3MF) has
  no faces and holes to mount by`), a face that is not flat (`the mount
  face is flat; …`), and a round face with its own message (`the face
  picked is round: a component picked by a round face is mounted as a
  shaft into a hole, without a mount setup; click the hole to put it in`),
  a pick off the component, a hole not square to the face, no
  hole, a hole twice, a face name its frames use already.

### Mount Component > The preview

- **A component without its setup.** It takes `setup: {face, holes}`, the
  picks `build_mount_setup` would take, for a component that has no mount
  setup yet: the preview reads them as that setup, together with the
  mount frames the component has, as the mount will once the setup is made.
  A component that has its setup ignores it.

### Mount Component > The mounts listed

`build_mounts` lists each mounted component with:

- `setup`: the mounted component's mount setup frames (its
  `mount:<frame>` joint origins, `build_mount_setup`'s or carried by a
  copy, in the component or a component placed in it, `F12`); a setup is
  listed in one mount only, the component's earliest in the timeline (a
  setup several mounts share is in the first's), and a setup with no
  mount is in no list;

### Mount Component > Replacing Build and mounted parts

- **A replacement without a mount setup** is refused in words (`<name>
  has no mount setup: pick the face it lies on and its mount holes, then
  replace again`), with nothing changed: the old component stays, unless
  `replace_component` takes `mount_setup`:
  - `"later"`: the replacement takes the Build record (and keeps the
    joint, points and holes as Replace left them), with the warning
    `<name> has no mount setup yet: ...`; the answer has
    `mount_setup_needed: true`. `build_mount_edit` on it once it has a
    setup mounts it again (the same points and holes, new diameters).
  - `{"face": ..., "holes": [...], "name": ...}`: picks on the
    replacement's bodies, as `build_mount_setup`'s; the setup is made on
    it in the same undo step and it is mounted again at once.
  - A replacement that has a setup ignores `mount_setup`. A replacement
    of the design (`with`) gets the picks' setup before Replace moves the
    mount after it; with `"later"` the mount moves after it without a
    setup.

## Mount Component: a shaft into a hole

The record: the component's Build record (role `mounted`) keeps the joint
and no `adds`, its `mount` the fields with `kind` `shaft`
(`build_mounts`' `mount.kind`). `build_mounts` lists it, the timeline's
mount cell holds its joint, `build_mount_dissolve` and `build_mount_remove`
take it as any mount, also in an operation of several, where a shaft
mounted again stays. `build_mount_edit` (and Build's edit of a mounted
component) mounts it again with the fields given over its record's
(`hole`, `flip`; a profile mount's field is refused in words: `a shaft
mount is changed by its shaft, hole, depth, joint, angle, flip and
clearance`). A repeat or a pattern of a shaft mount is refused in words.
Replace Component of a shaft-mounted component needs no mount setup
([Replacing Build and mounted
parts](#replacing-build-and-mounted-parts)).
`build_mount_setup` refuses a round face, pointing here ([Mount
setup](#mount-setup)).
