{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "ground_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/ground_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/ground_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/ground_occurrence.json)

## Native command JSON Schema

Grounds an occurrence where it is (joints and drags do not move it), or frees it. Its reference: model\_reference \{"command": "ground\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "ground_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` grounded ` | ` boolean ` | No | true grounds it, false frees it | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "ground_occurrence",
    "occurrence": "O1"
  },
  {
    "cmd": "ground_occurrence",
    "grounded": false,
    "occurrence": "Bracket:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Grounds an occurrence where it is (joints and drags do not move it), or frees it. Its reference: model_reference {\"command\": \"ground_occurrence\"}.",
  "examples": [
    {
      "cmd": "ground_occurrence",
      "occurrence": "O1"
    },
    {
      "cmd": "ground_occurrence",
      "grounded": false,
      "occurrence": "Bracket:1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "ground_occurrence"
    },
    "grounded": {
      "default": true,
      "description": "true grounds it, false frees it",
      "type": "boolean"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "ground_occurrence",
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

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- **Grounding.** `ground_occurrence` grounds an occurrence where it is
  (joints and drags do not move it), or frees it: `Ground Plate:1`,
  `Unground Plate:1`; nothing when it is so already. A part of a linked
  design is grounded as the design grounds it: refused.

### Joints > What recompute does

At its point of the timeline, a joint resolves its frames (in the
components its paths end in, with that point's bodies, sketches and
construction geometry) and the joint solver solves it together with the
joints in effect before it in the same component that share moving units
with it, directly or through each other, from where the occurrences are
at that point:

- **Ground.** Ground (`ground_occurrence`) keeps an occurrence where it is
  from then on: grounded before a joint, it stays and the joint moves its
  other side, also when it is the first pick. Grounding after a joint
  moved it keeps it where the joint put it while the joint is there; it
  does not put it back. Deleting the joint, undo or a Move with the
  occurrence's own placement do.

### Joints > Joints in library designs

A library design whose parts are components joined by joints (a box
whose lid turns on a revolute hinge with limits, a folding stand, a
clamp) keeps its components and joints when it is inserted, so that its
hinge opens and closes in the design with Drive Joint and Animate Joint
and its limits hold. It is the mechanism of [A design linked with its
components](linked-designs.md#a-design-linked-with-its-components),
for library parts:

- **Script-built designs.** A library's generator makes such a design
  with commands alone, in a script (`run_script`, `mitcad-cli run`):
  `create_component` for each part (with its `transform`), the part's
  features while it is active, `activate_component` of `C0`,
  `ground_occurrence`, and `add_joint` with its `kind`, origins on the
  parts (`{"occurrence": "Lid:1", "geometry": {"point": [0, 0, 0]}}`) and
  `limits`; an `expect` of the `joints` query checks that it holds.

## Ground first component

Preferences › Design › Ground first component (off by default) grounds the first component of a design, so that it is not
dragged away from the design origin by mistake. Two places use it:

- **Commands**: with `Document::set_ground_first_component(true)`, an
  edit that places a new occurrence in the root while the root held no
  occurrence before it grounds that occurrence (the first, by uid, when
  it places several) in the edit's own undo step: `create_component`
  (New Component, also the Browser's), a feature's New Component
  operation, `insert_component` (a file or a library component), and any
  other edit that places one there. One undo step takes back both. An occurrence
  the edit only moved into the root, one placed beside another occurrence
  of the root or inside another component, and every later one stay as
  they are. `ground_occurrence` frees it as any other.

## The first inserted occurrence grounded

- **What.** Only the insert's own occurrence, where the insert put it (at
  its `transform`), as `ground_occurrence` grounds it; the other parts of
  a library design of several parts, the occurrences inside the source and
  their grounding stay as they came. Another occurrence of a component the
  design has (a reused one) qualifies the same way.

- **Answer.** `first` (true) for a free placement into a component that
  had no occurrences, with or without `ground_first`; `grounded`
  (`occurrence`, `name`, the Browser's name such as `Base:1`) when
  `ground_first` asked for it and it is grounded: by that, or by the flag of
  [Ground first component](#ground-first-component), which grounds the
  root's first occurrence in the insert's own edit. An insert without
  `ground_first` and a mount's placement have no `grounded`, whatever the
  flag. `create_component` answers `first` too when the new component's
  occurrence is the only one where it went: Component from Web, which
  places a download with Move/Copy first, grounds it with
  `ground_occurrence` once it is placed and joins that to the insert's step
  when nothing came between. One the flag grounded is freed in that step
  before Move/Copy starts, so that its placement joins the step too.
