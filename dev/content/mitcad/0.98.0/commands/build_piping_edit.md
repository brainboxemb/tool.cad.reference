{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "build_piping_edit",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/build_piping_edit.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/build_piping_edit.json)

Piping

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/build_piping_edit.json)

## Native command JSON Schema

Changes a placed piping component: its choices (another size, shape or component), angle, depth and length; it stays joined to what it is on and to what is joined to it. One undo step. Fields left out go back to their defaults, so give what the build\_piping\_part query answers with the changes. Result: component, occurrence, misfits (the joined components whose ends no longer fit, with the reason; they stay joined), warnings. model\_reference \{"section": "Piping"\}. Its reference: model\_reference \{"command": "build\_piping\_edit"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_piping_edit" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The placed component's occurrence (its path from the active component) |  |
| ` choice ` | ` object ` | No | The choices, each narrowing those after it; one that is not possible goes to the nearest possible one, and one left out to the picked end's or the first |  |
| ` depth ` | ` number \| string ` | No | As build\_piping's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` length ` | ` number \| string ` | No | A pipe's length; left out: as it is: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` rotate ` | ` number \| string ` | No | As build\_piping's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` to ` | ` object ` | No | As build\_piping's |  |


### Structure: ` choice `

- ` by_hand ` — ` array ` of (` string `): The choices that stay when the picked end asks for others: its material, joint, size or wall
    - ` Array item ` — ` string `: enum: ` ["material", "joint", "shape", "other_end", "size", "component", "connected_end", "options"] `
- ` component ` — ` object `: One of several components that fit
    - ` component ` — ` string ` (required in this object)
    - ` library ` — ` string ` (required in this object)
- ` connected_end ` — ` string `: The end that is joined, by its name
- ` joint ` — ` string `: The way of joining at the connected end; enum: ` ["threaded", "press", "welded", "flanged", "soldered", "compression", "push_fit", "glued", "grooved"] `
- ` material ` — ` string `: The material as the libraries name it (Stainless steel)
- ` options ` — ` object `: The component's other options by name (a wall, a reducer's second size)
- ` other_end ` — ` string `: Whether the other end takes a pipe or goes into a fitting; enum: ` ["inside", "outside"] `
- ` shape ` — ` string `: enum: ` ["pipe", "elbow_90", "elbow_45", "tee", "cross", "reducer", "coupling", "nipple", "union", "cap", "flange"] `
- ` size ` — ` string `: The size at the connected end as the library writes it (DN 25, 22, 1/2)
- ` standard ` — ` string `
- ` supplier ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "choice": {
      "joint": "press",
      "material": "Stainless steel",
      "shape": "elbow_45",
      "size": "22"
    },
    "cmd": "build_piping_edit",
    "occurrence": "O2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a placed piping component: its choices (another size, shape or component), angle, depth and length; it stays joined to what it is on and to what is joined to it. One undo step. Fields left out go back to their defaults, so give what the build_piping_part query answers with the changes. Result: component, occurrence, misfits (the joined components whose ends no longer fit, with the reason; they stay joined), warnings. model_reference {\"section\": \"Piping\"}. Its reference: model_reference {\"command\": \"build_piping_edit\"}.",
  "examples": [
    {
      "choice": {
        "joint": "press",
        "material": "Stainless steel",
        "shape": "elbow_45",
        "size": "22"
      },
      "cmd": "build_piping_edit",
      "occurrence": "O2"
    }
  ],
  "properties": {
    "choice": {
      "additionalProperties": false,
      "description": "The choices, each narrowing those after it; one that is not possible goes to the nearest possible one, and one left out to the picked end's or the first",
      "properties": {
        "by_hand": {
          "description": "The choices that stay when the picked end asks for others: its material, joint, size or wall",
          "items": {
            "enum": [
              "material",
              "joint",
              "shape",
              "other_end",
              "size",
              "component",
              "connected_end",
              "options"
            ],
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "additionalProperties": false,
          "description": "One of several components that fit",
          "properties": {
            "component": {
              "type": "string"
            },
            "library": {
              "type": "string"
            }
          },
          "required": [
            "library",
            "component"
          ],
          "type": "object"
        },
        "connected_end": {
          "description": "The end that is joined, by its name",
          "type": "string"
        },
        "joint": {
          "description": "The way of joining at the connected end",
          "enum": [
            "threaded",
            "press",
            "welded",
            "flanged",
            "soldered",
            "compression",
            "push_fit",
            "glued",
            "grooved"
          ],
          "type": "string"
        },
        "material": {
          "description": "The material as the libraries name it (Stainless steel)",
          "type": "string"
        },
        "options": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "The component's other options by name (a wall, a reducer's second size)",
          "type": "object"
        },
        "other_end": {
          "description": "Whether the other end takes a pipe or goes into a fitting",
          "enum": [
            "inside",
            "outside"
          ],
          "type": "string"
        },
        "shape": {
          "enum": [
            "pipe",
            "elbow_90",
            "elbow_45",
            "tee",
            "cross",
            "reducer",
            "coupling",
            "nipple",
            "union",
            "cap",
            "flange"
          ],
          "type": "string"
        },
        "size": {
          "description": "The size at the connected end as the library writes it (DN 25, 22, 1/2)",
          "type": "string"
        },
        "standard": {
          "type": "string"
        },
        "supplier": {
          "type": "string"
        }
      },
      "type": "object"
    },
    "cmd": {
      "const": "build_piping_edit"
    },
    "depth": {
      "description": "As build_piping's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "length": {
      "description": "A pipe's length; left out: as it is: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "occurrence": {
      "description": "The placed component's occurrence (its path from the active component)",
      "type": "string"
    },
    "rotate": {
      "description": "As build_piping's: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "description": "As build_piping's",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "build_piping_edit",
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

## Piping

Pipe lines from library components joined end by end: pipes,
elbows, tees, reducers, flanges and so on. What makes a component a piping
component, the `piping` block of its library and the `port` of its mount
frames, is in [Pipe ends](linked-designs.md#pipe-ends) and
[docs/libraries.md](../../../../docs/libraries.md#piping-components). A
placed one is an ordinary library component with options, joined by one of
its ends; every other command works on it.

```json
{"cmd": "build_piping", "choice": {"material": "Stainless steel", "joint": "press", "shape": "pipe", "size": "22"}, "length": 500}
{"cmd": "build_piping", "choice": {"material": "Stainless steel", "joint": "press", "shape": "elbow_90"},
 "at": {"occurrence": "O1", "frame": "end_b"}, "rotate": "90 deg"}
{"cmd": "build_piping", "choice": {"shape": "pipe"}, "at": {"occurrence": "O2", "frame": "end_b"},
 "to": {"occurrence": "O5", "frame": "end_a"}}
{"cmd": "build_piping", "choice": {"joint": "flanged", "shape": "flange"}, "at": {"occurrence": "O6", "frame": "end_b"},
 "flange_set": true, "weld_seam": true}
```

**Fields of `build_piping`** (each may be left out):

- `choice`: `material`, `joint` (`threaded`, `press`, `welded`, `flanged`,
  `soldered`, `compression`, `push_fit`, `glued`, `grooved`), `shape`
  (`pipe`, `elbow_90`, `elbow_45`, `tee`, `cross`, `reducer`, `coupling`,
  `nipple`, `union`, `cap`, `flange`), `other_end` (`inside`, `outside`),
  `size` (at the connected end, as the library writes it), `component`
  (`{"library", "component"}`), `supplier`, `standard`, `options` (the
  component's other options by name, as texts) and `connected_end` (the
  name of the end that is joined). They narrow the components in that
  order; one that is not possible goes to the nearest possible one, and
  one left out to the picked end's or the first. `by_hand` lists the
  choices that stay when the picked end asks for others: `material`,
  `joint`, `shape`, `other_end`, `size`, `component`, `connected_end`,
  `options`.
  A component welded to a picked butt-weld end takes that end's wall where
  the libraries have it: a `component` or an option given
  without being in `by_hand` gives way to it, and so does the default.
  An option that the rows of a closed table leave open (`open`, such as a
  material) can have each of its listed values.
  A `connected_end` goes with its `component`: when the other choices lead
  to another component than the one given, its first end that fits is
  joined.
- `at`: what it is joined to, as `mount.at` of `insert_component`: a pipe
  end by its `frame`, a point (`point`) anywhere on a placed piping
  component (its free end nearest to the point), a round end or a hole of
  any body, a flat face or a plane. Without it the component goes to the
  origin of the active component.
- `rotate`: the turn about the line. 0 is where the end's x axis lies up
  (along X on an upright line), when the line runs along an axis of the
  component; between two flanges it goes to the nearest whole bolt hole,
  so that the holes meet.
- `depth`: the distance of the two ends, 0 or more, by the way of joining:
  a thread's gap (`gap` of the joint), the insertion depth (press, solder,
  compression, push-fit, glue, socket weld), the root gap (butt weld) or
  the gasket's thickness (flange). Without it the components' own.
- `length`: a pipe's length from end to end, within its `min` and `max`.
- `to` instead of `length`: another free end on the pipe's axis that faces
  it, or a flat face its axis meets. The pipe goes into that end by the
  end's own depth, its length comes from a [bound
  length](#bound_length) and follows when the end or the face moves.
- `flange_set`: a flange with the matching flange of its size and type,
  the gasket between and the bolts with their nuts in all holes, a washer
  under each nut where a library has one. On a picked flange only what is
  missing is added. A flange of several components (a loose flange: a collar
  and the ring that turns on it) gets the same; one with no free flange face
  gets nothing, and `warnings` tells it.
- `weld_seam`: butt welds and socket welds with a [weld](solid-features.md#weld) as
  thick as the wall: a square groove weld through the root gap, a fillet
  weld round a socket's rim, also where the bore has play round the pipe (a
  slip-on flange; the fillet's `root_gap` is the wall). It names the two
  bodies, so it follows them. The two components may be two copies of one.
  The groove has no root gap of its own: it is as wide as the ends are apart
  and follows them, up to 10 mm or three times the wall, whichever is more; a
  wider one gets that `root_gap`, which `build_piping_edit` keeps up. Ends
  without a root gap get no seam, and `warnings` tells it.

What fits: threads as [Gap: joints of threaded
ends](assemblies.md#gap-joints-of-threaded-ends) tells; press, solder, compression, push-fit and glued
ends by the outside diameter, a pipe or a fitting's plain end into a
fitting; butt welds by the outside diameter, with a warning when the walls
differ; flanges by size, pressure class, standard and bolt circle.
Anything else is refused in words and nothing is placed.

The answer: `component`, `occurrence`, `name`, `joint`, `bound_length` (a
pipe with `to`), `set` (a list of `{"role", "component", "occurrence",
"name"}`, the roles `flange`, `gasket`, `washer`, `bolt`, `nut`), `welds`, `next`
(`{"occurrence", "frame"}`, the free end a line goes on from: the one
across from the joined end, a tee's run) and `warnings` (what of a flange
set no library has, a seam that cannot be made, walls that differ). One
undo step.

**`build_piping_edit`** changes a placed one: `occurrence` with `choice`,
`rotate`, `depth`, `length` and `to` as above. What it is joined to stays,
and so do the joints on its other ends, which go to the ends of the same
names, else to those left. A pipe that runs to an end keeps running there
until a `length` is given. Fields left out are the defaults, so give what
`build_piping_part` answers with the change made. The answer: `component`,
`occurrence`, `name`, `misfits` (`{"name", "problem"}` of the joined
components whose ends no longer fit; they stay joined) and `warnings`. One
undo step. Only the one occurrence changes.

The weld seams at its ends stay with the joint: after another size or shape
each joins the new component's body, as thick as the thinner wall is then
(a size typed into the weld by hand stays). A seam that cannot be made, as
with a root gap of 0, stays in the design with its error, `warnings` names
it, and it is there again when a later edit makes room for it.

**Queries.**

- `build_piping_choices` with the fields of `build_piping`, or with
  `occurrence` and those of `build_piping_edit`: what can be chosen and
  what the choices come to; nothing changes and no library's design is
  read for it but the one placed on an ordinary body. `materials`;
  `joints` and `shapes` (`{"name", "possible"}`); `other_ends` (both, or
  empty when there is nothing to choose); `sizes`; `components`,
  `suppliers`, `standards` (a choice when there are several); `options`
  (`{"name", "values", "value"}`, in the order of the component's table,
  without those whose value follows from the others, such as the insertion
  depth of a reducer's small end); `connected_ends`; `choice` (the choices
  now, its `options` those given that hold) and `moved` (those that were not
  possible, `options` among them); `rotate` (`value`, its
  `step` and `fine` step, and `base`, where 0 is from the target's x axis
  about its z, radians); `depth` (`kind`: `gap`,
  `insertion_depth`, `root_gap`, `gasket`; `default`, `value`); `length`
  (`min`, `max`, `value`, `run`: it has a `to`, `from`: where along the
  target's z it counts from); `picked` (the component: `library`, `url`,
  `rev`, `component`, `name`, `access`, `config`, `shape`, `material`,
  `connected_end`, `options`: the values of all its options, `offered`: the
  version of its library that MitCad Cloud
  offers while the library is not on this computer, which
  `community_library_fetch` gets before it can be placed); `target` (`kind`: `end`, `round`, `flat`; an end as
  `build_piping_ends` gives it); `at` (the target's frame in the design);
  `insert` (the component as `mount_preview` and `insert_component` take
  it: `library`, `parameters`, `mount`; null when its library is not here);
  `problem` (why it cannot be placed, in words) and `notes`.
- `build_piping_ends`: the pipe ends in the active component and in what
  is placed in it: `ends`, a list of `occurrence`, `path_name`,
  `component`, `frame`, `feature`, `free`, `size`, `joint`, `side`,
  `wall`, `class`, `standard`, `diameter`, `shape`, `material` and `at`.
  An end is not free when a joint is on it or on another joint origin of the
  same end (on its axis, pointing the same way, from the rim to its insertion
  depth: a socket joined at its stop), when a pipe runs to it, or when it is
  such a pipe's far end. The ends of a component made of several have the
  path to the one they are in.
- `build_piping_part` with `occurrence`: `choice`, `rotate`, `depth` (null:
  the components' own), `length` and `to` as `build_piping_edit` takes
  them, `component`, `name`, `shape`, `joint`.

```json
{"query": "build_piping_choices", "choice": {"shape": "elbow_90"}, "at": {"occurrence": "O1", "frame": "end_b"}}
{"query": "build_piping_ends"}
{"query": "build_piping_part", "occurrence": "O2"}
```

**Lists.** A pipe's `designation` in `parts_list` gives its size, material
and cut length (`Press pipe 22, Stainless steel, 500 mm`): the library's
designation first, then what it does not say already. `build_cut_list` has a row for every pipe of its own size,
material and length, without stock.

**Limits.** The bolts, nuts and washers come from the component libraries on
this computer, by the standard, the thread and the length that a library
gives them, whatever their ids ([which
standards](../../../../docs/libraries.md#bolts-nuts-and-washers)): the
shortest screw that is as long as the grip, the washer and the nut (heights
of ISO 4032, and of ASME B18.2.2 to 3 inches). An inch size without its
threads per inch is the coarse thread, over 1 inch also the one of 8 threads
per inch: the one that the libraries have both a screw and a nut of. What
none has is left out and told, a washer without a word. They are components
of their own: an edit of a flange's size does not change them.
A weld between two copies of one component is left out and told, because
a weld names its two bodies. A pipe already placed can run to an end that
was there before it; for a later one it is placed again.

Code: `core/model/src/pipe_fit.rs` (what fits, depths, angle steps),
`core/model/src/document/pipe_ends.rs` (the design's ends and what a pick
is), `core/model-build/src/piping_choice.rs` (the choices),
`core/model-build/src/piping.rs` (placing and editing),
`core/model-build/src/piping_set.rs` (flange sets, welds),
`core/model/src/fasteners.rs` (what a bolt, a nut and a washer is),
`core/model-api/src/piping.rs`. Tests:
`core/model-tests/build-frames/src/piping_7161_tests.rs` and
`piping_7429_tests.rs`, `cli.piping`, `app.ui-build-piping`.
