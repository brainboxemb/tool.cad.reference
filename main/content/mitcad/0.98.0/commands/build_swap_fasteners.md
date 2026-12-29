{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "build_swap_fasteners",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/build_swap_fasteners.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/build_swap_fasteners.json)

BUILD: choosing and swapping fasteners

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/build_swap_fasteners.json)

## Native command JSON Schema

Swaps fasteners in place for another fastener; a connector's keep clear of each other along elongated holes. Result: the swapped components, their sizes, warnings and designation, and clashes with the fasteners that still touch. model\_reference \{"section": "BUILD: choosing and swapping fasteners"\}. Its reference: model\_reference \{"command": "build\_swap\_fasteners"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "build_swap_fasteners" ` | Yes |  |  |
| ` fasteners ` | ` array ` of (` string `) | Yes | The fasteners to swap (components) |  |
| ` part ` | ` object ` | Yes | The fastener they become; its config the size (left out: a wood fastener sized from the members it joins, another its default row): \{"source": "S\<n\>", "config"\} reuses a source of the design (a library part is \{"library", "url", "rev", "component", "config"\}, which MCP refuses) |  |


### Structure: ` fasteners `

- ` Array item ` — ` string `

### Structure: ` part `

- ` component ` — ` string `: A library's component
- ` config ` — ` string `: Its configuration row (a size); left out: the source's default
- ` library ` — ` string `: A library
- ` parameters ` — ` object `: Values of its options by name (expressions of the design's parameters); the command's own parameters win
- ` rev ` — ` string `: The library's version
- ` source ` — ` string `: A source of the design; pattern: ` "^S[0-9]+$" `
- ` url ` — ` string `: The library's address

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "build_swap_fasteners",
    "fasteners": [
      "C41",
      "C42"
    ],
    "part": {
      "config": "M6x16",
      "source": "S4"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Swaps fasteners in place for another fastener; a connector's keep clear of each other along elongated holes. Result: the swapped components, their sizes, warnings and designation, and clashes with the fasteners that still touch. model_reference {\"section\": \"BUILD: choosing and swapping fasteners\"}. Its reference: model_reference {\"command\": \"build_swap_fasteners\"}.",
  "examples": [
    {
      "cmd": "build_swap_fasteners",
      "fasteners": [
        "C41",
        "C42"
      ],
      "part": {
        "config": "M6x16",
        "source": "S4"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "build_swap_fasteners"
    },
    "fasteners": {
      "description": "The fasteners to swap (components)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "part": {
      "additionalProperties": false,
      "description": "The fastener they become; its config the size (left out: a wood fastener sized from the members it joins, another its default row): {\"source\": \"S<n>\", \"config\"} reuses a source of the design (a library part is {\"library\", \"url\", \"rev\", \"component\", \"config\"}, which MCP refuses)",
      "properties": {
        "component": {
          "description": "A library's component",
          "type": "string"
        },
        "config": {
          "description": "Its configuration row (a size); left out: the source's default",
          "type": "string"
        },
        "library": {
          "description": "A library",
          "type": "string"
        },
        "parameters": {
          "description": "Values of its options by name (expressions of the design's parameters); the command's own parameters win",
          "type": "object"
        },
        "rev": {
          "description": "The library's version",
          "type": "string"
        },
        "source": {
          "description": "A source of the design",
          "pattern": "^S[0-9]+$",
          "type": "string"
        },
        "url": {
          "description": "The library's address",
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "fasteners",
    "part"
  ],
  "title": "build_swap_fasteners",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP runs it only with part.source, a source the design has (\"S1\": the library_parts query lists them); a part read from a library (part.library, url, rev) is refused.",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## BUILD: choosing and swapping fasteners

The wood fastener of a timber frame and of a spacing set, its size and
count, and fasteners of a design made from another fastener where they
are. The app's Timber tool chooses them in its Frame and
Spacing modes, Swap Fastener swaps them (`app/COMMANDS.md`, *Timber* and
*Swap Fastener*). Code: `core/model-build/src/frames.rs`, `spacing.rs`,
`swap.rs`; tests `core/model-tests/build-timber/src/fastener_tests.rs`.

**A frame's fastener.** `build_frame` (and a frame's `build_edit`) takes
`fastener` (a wood screw or nail, *Wood fasteners*) and `fastener_count`
(how many at each junction, default 2). With a row in `fastener.config`
every junction gets that size (a nail `3.1x90`); without one each
junction's are sized from its members, as `build_connect` sizes them. The
definition keeps both: a frame laid out again drives the same fastener,
size and count. The warnings are `build_connect`'s (the first ten). The
fasteners of all the junctions are placed together and the design is
computed once for them; a frame, or a spacing set, that is cancelled while
they are computed is not placed at all.

**The default fastener**. The model takes the fastener it is
given; without `fastener` a frame has none. The app's Timber tool sends,
until the user chooses another, the library's default wood fastener:
the one marked `wood.default` (`docs/libraries.md`, *Timber parts*;
`library_build_candidates` with `kind: wood` lists it first). MitCad's
library marks **Wood screw, countersunk**, seated by its head's top
(flush with the wood, *Seating* below), not the pan-head **Connector
screw** (`head_underside`, for a metal connector's plate), which by name
came first and stood proud of every default frame. Without a mark the
app takes the first screw seated by its head's top. Tests:
`core/vcs/src/tests/library_build.rs` (the mark, the picker's order, the
shipped group file's one default) and `tools/cli/build-timber-test.cmake`
(the generated library's first wood fastener, a frame with it seated
flush).

**A spacing set's fasteners.** `build_place` with `spacing` takes
`spacing.fastener` and `spacing.fastener_count` (as a frame's; none: no
fasteners, the default). Each member is then fastened to its hosts: at
every junction of a member with a part outside the set that has no
connector (a joist on the beams it stands on and reaches, a deck board on
each joist it crosses), `fastener_count` of them as `build_connect` drives
them, in the same undo step as the set. The answer adds `fasteners`, the
junctions fastened, and its `warnings` the fasteners'. The set keeps them
in its definition: `build_edit` with `spacing` (which may change
`fastener` and `fastener_count`) takes the set's fasteners away and
drives them anew with the members, in its one undo step, and answers
`fasteners` too; `build_remove` with `"set": true` removes them with the
set. A set's fasteners are the wood fasteners at junctions of exactly one
of its members with another part; one connected there by hand is taken
away with them when the set is laid out again.

```json
{"cmd": "build_swap_fasteners", "fasteners": ["C41", "C42"],
 "part": {"library": "mitcad-parts", "url": "...", "rev": "...", "component": "ring-nail",
          "config": "3.1x90"}}
```

**Swapping fasteners.** `build_swap_fasteners` makes each fastener of
`fasteners` (components of
role `fastener`) from `part`, in place: the component, its occurrence,
its derived part (another source and row), its joint (holding it by the
new part's frame of the same kind) and its junction stay, so it stays
where it is and what removes or lists it finds it where it was; its name
becomes the new designation. One undo step, `Swap 2 fasteners for Ring
nail 3.1x90`.

- **Which can replace which.** A wood screw or nail (a `wood` block)
  only another wood fastener (`... is no wood screw or nail: C41 is
  driven into timber`); a connector's nut, screw or washer only another
  fastener without `wood`, and when both name slot `systems`, one that
  fits (`the systems do not fit: ...`). Another part is refused (`... is
  no fastener`).
- **The size.** `part.config` names the row. Left out, a wood fastener at
  a junction is sized from the junction's members as `build_connect`
  sizes it (once per junction); one without a junction (a hanger's
  screws) and a connector's fastener take the source's default row.
- **The warnings** of each wood fastener at its junction for the new
  size, as `build_connect` gives them (embedment, edges, the member's
  end, through), numbered by the fastener's place at its junction.
- **Clear of each other.** A connector's fasteners move along elongated
  holes where the new size would touch another, in the same undo step
  ([A connector's fasteners keep clear of each other](#a-connectors-fasteners-keep-clear-of-each-other)).
- The answer: `swapped` (the components), `count`, `designation`,
  `sizes` (`[{component, config, diameter, length}]`, the diameter and
  length a wood fastener's) and `warnings`; `clashes` and `notices` when
  a connector's fasteners still touch.


### BUILD: profile assemblies > Classes

- `build_frame` and `build_swap_fasteners` are class `remote`;
  `build_swap_fasteners` with `part.source` is class `model`.

### A sketch's region as a profile's section > A connector's fasteners keep clear of each other

Which commands check, and what:

- all fasteners of the connector when one of them gets another size:
  `build_edit` of the fastener with `config` or `parameters`, and
  `build_swap_fasteners`;

Each moves them as below and answers `clashes` for those no move clears.
A new size works the places of all the connector's fasteners out anew from
their holes' centres, so they stand as if placed in that size (back in the
middle when a smaller head needs no move), in the command's own undo step.
When a later step of `build_edit` or `build_swap_fasteners` fails or is
cancelled (these moves, or the joints of a member along a sketch line kept
anew), the design, Undo and Redo are as before the command.
