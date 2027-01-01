{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_shaft",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/build_mount_shaft.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/build_mount_shaft.json)

Mount Component: a shaft into a hole

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/build_mount_shaft.json)

## Native command JSON Schema

Mounts a component as a shaft into a hole of any body of the design: its round face (or its shaft mount frame) goes coaxially into the hole's round wall or rim, its tip into the hole from the side the hole opens on, flush with the mouth at depth 0. One joint in the Build host (revolute by default, rigid with an angle about the axis); nothing is cut. A component mounted as a shaft already is mounted again (its edit), its shaft and hole kept when left out. With series it joins the operation of another mounted component (build\_mounts' operation), which the timeline shows as one cell. One undo step. Result: component, occurrence, joint, warnings (a shaft larger than the hole, or smaller by more than the clearance; deeper than a blind hole). The build\_mount\_shaft\_preview query previews it. model\_reference \{"section": "Mount Component: a shaft into a hole"\}. Its reference: model\_reference \{"command": "build\_mount\_shaft"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_mount_shaft" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component to mount (uid or name) |  |
| ` angle ` | ` number \| string ` | No | A rigid joint's turn about the axis (a number in radians or a text with its unit): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` clearance ` | ` number \| string ` | No | How much smaller than the hole the shaft may be without a warning, mm (0.5 when left out): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` depth ` | ` number \| string ` | No | How far the tip goes into the hole past its mouth, mm; negative: out of it; 0 (flush) when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` flip ` | ` boolean ` | No | The round face's other end into the hole | default: ` false ` |
| ` hole ` | ` object ` | No | The hole: \{"occurrence" (the path from the Build host to the hole's component, "" for the host's own bodies), "geometry" (the hole's round face, its rim or the joint origin of its mount frame) or "frame" (the name of its mount frame), "point" (the click in the Build host, which picks the end of a hole open at both ends)\}; an edit keeps its record's when left out |  |
| ` joint ` | ` string ` | No | revolute (the shaft turns freely about its axis, the default) or rigid | enum: ` ["revolute", "rigid"] ` |
| ` point ` | ` array ` of (` number `) | No | The preview's only; the command refuses it | minItems: ` 3 `; maxItems: ` 3 ` |
| ` series ` | ` string ` | No | A component mounted by Mount Component (uid or name) whose operation this mount joins, on a profile or as a shaft; a shaft that is in it already stays one mount of it |  |
| ` shaft ` | ` object ` | No | The shaft's round face on the component (\{"body", "face"\}); left out: its shaft mount frame, or in an edit the face its record keeps |  |


### Structure: ` point `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_mount_shaft",
    "component": "Rod",
    "depth": 5,
    "hole": {
      "geometry": {
        "body": "F2.b0",
        "face": "F3:wall"
      },
      "occurrence": "Block:1"
    },
    "shaft": {
      "body": "F4.b0",
      "face": "F4:side0"
    }
  },
  {
    "cmd": "build_mount_shaft",
    "component": "Pin",
    "hole": {
      "frame": "bore",
      "occurrence": "Block:1"
    },
    "series": "Rod"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mounts a component as a shaft into a hole of any body of the design: its round face (or its shaft mount frame) goes coaxially into the hole's round wall or rim, its tip into the hole from the side the hole opens on, flush with the mouth at depth 0. One joint in the Build host (revolute by default, rigid with an angle about the axis); nothing is cut. A component mounted as a shaft already is mounted again (its edit), its shaft and hole kept when left out. With series it joins the operation of another mounted component (build_mounts' operation), which the timeline shows as one cell. One undo step. Result: component, occurrence, joint, warnings (a shaft larger than the hole, or smaller by more than the clearance; deeper than a blind hole). The build_mount_shaft_preview query previews it. model_reference {\"section\": \"Mount Component: a shaft into a hole\"}. Its reference: model_reference {\"command\": \"build_mount_shaft\"}.",
  "examples": [
    {
      "cmd": "build_mount_shaft",
      "component": "Rod",
      "depth": 5,
      "hole": {
        "geometry": {
          "body": "F2.b0",
          "face": "F3:wall"
        },
        "occurrence": "Block:1"
      },
      "shaft": {
        "body": "F4.b0",
        "face": "F4:side0"
      }
    },
    {
      "cmd": "build_mount_shaft",
      "component": "Pin",
      "hole": {
        "frame": "bore",
        "occurrence": "Block:1"
      },
      "series": "Rod"
    }
  ],
  "properties": {
    "angle": {
      "description": "A rigid joint's turn about the axis (a number in radians or a text with its unit): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "clearance": {
      "description": "How much smaller than the hole the shaft may be without a warning, mm (0.5 when left out): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "cmd": {
      "const": "build_mount_shaft"
    },
    "component": {
      "description": "The component to mount (uid or name)",
      "type": "string"
    },
    "depth": {
      "description": "How far the tip goes into the hole past its mouth, mm; negative: out of it; 0 (flush) when left out: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "flip": {
      "default": false,
      "description": "The round face's other end into the hole",
      "type": "boolean"
    },
    "hole": {
      "description": "The hole: {\"occurrence\" (the path from the Build host to the hole's component, \"\" for the host's own bodies), \"geometry\" (the hole's round face, its rim or the joint origin of its mount frame) or \"frame\" (the name of its mount frame), \"point\" (the click in the Build host, which picks the end of a hole open at both ends)}; an edit keeps its record's when left out",
      "type": "object"
    },
    "joint": {
      "description": "revolute (the shaft turns freely about its axis, the default) or rigid",
      "enum": [
        "revolute",
        "rigid"
      ],
      "type": "string"
    },
    "point": {
      "description": "The preview's only; the command refuses it",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "series": {
      "description": "A component mounted by Mount Component (uid or name) whose operation this mount joins, on a profile or as a shaft; a shaft that is in it already stays one mount of it",
      "type": "string"
    },
    "shaft": {
      "description": "The shaft's round face on the component ({\"body\", \"face\"}); left out: its shaft mount frame, or in an edit the face its record keeps",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "build_mount_shaft",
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

Mount Component: a shaft into a hole

| Command | Fields | Result |
|---|---|---|
| `build_mount_shaft` | `component`, `shaft`, `hole`, `depth`, `joint`, `angle`, `clearance`, `flip`, `series` (below) | as `build_mount`'s: `component`, `occurrence`, `joint`, empty `points`, `holes` and `hardware`, `warnings`; one undo step `Mount <name>` (`Edit <name>` when it mounts a shaft mount again) |

## Mount Component

| Command | Fields | Result |
|---|---|---|
| `build_mount_setup` | `component` (uid or name; the root by its name or `C0`), `face` (a flat face of its bodies), `holes` (round edges, hole faces or slots), `name` (the face frame's; `base` when left out) | `{component, face: {feature, name}, holes: [{feature, name, diameter}]}`; one undo step `Mount Setup of <name>` ([Mount setup](#mount-setup)) |
| `build_mount` | `component`, `at`, `side`, `across`, `rotate`, `flip`, `face`, `holes`, `hole`, `hardware`, `repeat`, `copy`, `series` ([Mounting](#mounting)); on a flat face `place`, `center`, `existing`, `measure_from` in place of `side`, `across`, `rotate` and `flip`; `holes_in` ([Mount Component on a flat face](#mount-component-on-a-flat-face)) | `{component, occurrence, joint, plane, points, holes, hardware, copies, warnings}` (`plane` null but for holes made in the assembly); one undo step `Mount <name>` |
| `build_mount_edit` | `component` and any of `build_mount`'s `at`, `across`, `rotate`, `flip`, `side`, `place`, `center`, `existing`, `holes_in`, `face`, `holes`, `hole` and `hardware` (null for each but `at`, `flip` and `hole` clears what the record keeps), `repeat` (the whole set), or `pattern` alone; another field is refused. A shaft mount takes `hole` and `flip` (its other fields through `build_mount_shaft` again) | as `build_mount`'s; one undo step `Edit <name>` (`Pattern <name>` for a pattern) ([Editing and keeping a mount up to date](#editing-and-keeping-a-mount-up-to-date)) |
| `build_mount_refresh` | `component`, `set` (true: every mount of its operation that is out of date) | `component`, with `set` also `refreshed` (the components whose holes were moved); its points and holes moved to the marker, one undo step `Bring the holes of <name> along` |
| `build_mount_take_out` | `component` (uid or name) | `component`, `rest`, `rest_kind`; one undo step `Take <name> out of <n> mounts` ([The mounts of one operation](#the-mounts-of-one-operation)) |
| `build_mount_dissolve` | `component` (uid or name), `set` ([which mounts](#a-mount-dissolved-or-removed)) | `component`, `dissolved` (the components whose mounts were dissolved), `features` (the features the mounts made, kept: joints, points, holes, the hardware's derived parts and joints), `hardware`; one undo step `Dissolve the mount of <name>` ([A mount dissolved or removed](#a-mount-dissolved-or-removed)) |
| `build_mount_remove` | `component` (uid or name), `set` | `component`, `unmounted` (the components), `removed`: `features`, `components` (the hardware); one undo step `Remove the mount of <name>` |

## Mount Component: a shaft into a hole

| Query | Fields | Result |
|---|---|---|
| `build_mount_shaft_preview` | `build_mount_shaft`'s fields, and `point` (top level: the pointer, in the Build host) | the shaft mount previewed without changing the design: `component`, `name`, `kind` `shaft`, `placed` (whether a hole places it), `placement` (`origin`, `x`, `y`, `z` in the design), `shaft_diameter`, `hole_diameter`, `hole_length`, `blind`, `depth`, `mouth` and `inward` (in the design), `joint`, `warnings`; `moved` (the move from where the component is drawn now, as rows) and `occurrence` (its path from the root) when it has an occurrence in the Build host. With no `hole` and a `point`, the shaft's ghost with its tip at the point, turned as it is now |

```json
{"cmd": "build_mount_shaft", "component": "Rod",
 "shaft": {"body": "F4.b0", "face": "F4:side0"},
 "hole": {"occurrence": "Block:1", "geometry": {"body": "F2.b0", "face": "F3:wall"},
          "point": [20, 203, 1]},
 "depth": 10, "joint": "revolute"}
```

Code: `mount_shaft` and `shaft_hole` in
`core/model/src/document/mount_setup.rs`; `core/model-build/src/mount_shaft.rs`;
`build_mount_shaft` and `mount_shaft_preview_json` in
`core/model-api/src/build.rs`. Tests:
`core/model-tests/build-frames/src/mount_shaft_4605_tests.rs`; the UI test
`app.ui-windows-build-mount-shaft`
(`tools/ui-scripts/build-mount-shaft.mitcad-ui`).

## Placing on a hole frame

| The component's frame | Its size |
|---|---|
| a **threaded pipe end**: a frame with a `thread`, or whose `diameter` is a pipe thread's of one of the design's thread features (`G`, `R`, `Rp`, `Rc`, `NPT`) | the size whose thread goes with the hole's, as joined threads are judged ([Gap: joints of threaded ends](assemblies.md#gap-joints-of-threaded-ends)). For a hole without a thread, the size whose inside thread's bore or outside diameter the hole has, or anything between them; where two sizes' ranges meet, the one with the nearer bore. The same the other way: a socket, an elbow or a cap on the thread, else on the diameter, of a pipe's end |
| a **bore**: another `hole` frame with a `diameter` (a press or a push-fit end, a hub) | the smallest size that goes onto the round end with at most 0.5 mm to spare. A thread on the end does not count |
| a **pin** or an axle: another `shaft` frame with a `diameter` | the largest size that goes into the hole with at most 0.5 mm to spare (the clearance `build_mount_shaft` allows without a warning). A thread in the hole does not count |
| a **screw**: a `shaft` frame without a `diameter`, with an outside metric or inch thread on its axis | the size of the thread the screw goes to, diameter and pitch; without one, the largest size that goes through the hole, of one diameter the coarse pitch |

## The mounts of one operation

One Mount Component often mounts several components. `build_mounts` gives
each of them the operation that made it, so that an application shows them
as one (the timeline's one cell with its mounted components as a tree):

- `operation_kind`:
  - `repeat`: a Count set (`build_mount`'s and `build_mount_edit`'s
    `repeat`), edited as one set by any of its mounts;
  - `pattern`: a pattern's or a mirror's copies with the mount they copy
    (`build_mount_edit`'s `pattern`); each is edited alone;
  - `series`: what one panel mounted one after the other (`build_mount`'s
    and `build_mount_shaft`'s `series`), on profiles and as shafts in
    holes; each keeps its own settings. A Count set or a pattern joined to
    a series is in it whole, and is still edited as one set;

`build_mount` and `build_mount_shaft` with `"series": "Bracket"` mount the
component and join the operation of the mounted component named, in one undo
step. A `series` is
kept with the design in the records (`{"series": "C5"}` in the first
mount's `spacing`, with the component of the series' first mount); a design
made before has none, so its Count sets and patterns are operations and its
other mounts are alone.

## Frames in flexible occurrences

The mount frames of what a flexible occurrence moves are where its joints
stand now, at every depth of nesting
([Flexible subassemblies](assemblies.md#flexible-subassemblies)):

- Mount Component (`build_mount`, `build_mount_shaft` and their previews)
  takes the frames of a flexible component it places where that
  occurrence's joints have them.
