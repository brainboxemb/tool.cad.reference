{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_policy",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_policy.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_policy.json)

Design policy

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_policy.json)

## Native command JSON Schema

Sets a component's design policy: a preset first, then settings changed (the others stay). Result: component, policy. Its reference: model\_reference \{"command": "set\_policy"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_policy" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component: its uid (C2; C0 the root) or name |  |
| ` policy ` | ` object ` | No | Settings to change, each true or false: sketches, features, components, attach\_to\_others, attachments\_from\_others, first\_sketch\_attaches, first\_sketch\_attachments\_from\_others, reference\_others, references\_from\_others; and movement, how its components may be moved and kept moved: free (default), joints (only along their joints, assembly constraints and rigid groups) or play (no kept moves, poses only) |  |
| ` preset ` | ` string ` | No | A preset applied first (defaults is hybrid) | enum: ` ["hybrid", "defaults", "part", "assembly"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_policy",
    "preset": "part"
  },
  {
    "cmd": "set_policy",
    "component": "C0",
    "policy": {
      "components": true,
      "reference_others": false
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a component's design policy: a preset first, then settings changed (the others stay). Result: component, policy. Its reference: model_reference {\"command\": \"set_policy\"}.",
  "examples": [
    {
      "cmd": "set_policy",
      "preset": "part"
    },
    {
      "cmd": "set_policy",
      "component": "C0",
      "policy": {
        "components": true,
        "reference_others": false
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_policy"
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    },
    "policy": {
      "additionalProperties": {
        "type": [
          "boolean",
          "string"
        ]
      },
      "description": "Settings to change, each true or false: sketches, features, components, attach_to_others, attachments_from_others, first_sketch_attaches, first_sketch_attachments_from_others, reference_others, references_from_others; and movement, how its components may be moved and kept moved: free (default), joints (only along their joints, assembly constraints and rigid groups) or play (no kept moves, poses only)",
      "type": "object"
    },
    "preset": {
      "description": "A preset applied first (defaults is hybrid)",
      "enum": [
        "hybrid",
        "defaults",
        "part",
        "assembly"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_policy",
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

Design policy

| Command | Fields | Result |
|---|---|---|
| `set_policy` | `component` (uid or name; the active one when left out), `preset` (optional, applied first), `policy` (optional: settings to change, the others stay) | `component`, `policy` |

## Design policy

**Linked designs.** A linked component follows its design's policy, with
every setting: the policy of the design's root, or of its one component
when the link stands for that ([A one-component design
inserted](assemblies.md#a-one-component-design-inserted)), whatever the link
is (plain, with its components, with options, chosen parts, an envelope,
sketches and construction geometry only, a library part). It takes it when
it is inserted and whenever its changed file is read: Update Link, Update
All Links, opening the holding design, Edit in Place taken back, Choose
Linked Parts, Show as Envelope; a library part when it is taken to another
version. A change of the policy alone in the design is a change of its
file: Update Link takes it as one undo step. A policy set on the linked
component here (`set_policy`) stays until then, when the design's takes
its place. A linked component of the design itself brings the policy it has
there: when A links B and B links C, C's changed policy reaches A once B
is updated and saved. A link saved before it followed the policy (no
`policy` in its `link` in the design file) takes its unchanged design's
once, at the next opening or Update Link, with the line `<component> takes
the design policy of <file>`. A linked circuit board's file has no policy:
its component keeps its own. Code:
`core/model/src/document/linked_policy.rs`; tests:
`core/model-tests/links/src/linked_policy_6600_tests.rs`.

`set_policy` is one undo step named `Policy of <name>` that recomputes
nothing.

Violations list each object once per setting: for containment the
objects directly in the owner (not the whole subtree), for attachments and
references the consumer sketch or feature (not each projected edge), with
the owners on the other side. The `components` query includes each
component's `policy`, and the design file stores `root_policy` and a
component's `policy` when they are not the general defaults (missing
settings are their general default, true; a stored policy has every
setting, except in an older file the two first-sketch settings, which
then read as on). The application leaves denied geometry
out of sketch-plane picking and its hover highlight
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Design policy").
`set_policy` is an MCP model command and the three queries are MCP
read-only queries. Tests: `core/model-tests/assembly/src/policy_tests.rs`.

### Design policy > Presets of new and closed designs

**Changing a preset where it fits.** The `policy` query's `presets` give,
for each preset, the blocked settings the owner's present objects would
break under it (`conflicts`, each `setting` and `count`). An empty list
means the preset fits as it is: a Hybrid root with geometry of its own and
no occurrence placed in it can take Component, one undo step with
`set_policy` that changes no content, undone in one step. A root with
components placed in it lists `components` for Component; one with
sketches or features of its own lists them for Assembly. The application
offers only the presets that fit from the Browser Root's icon and says
why the others do not ([app/COMMANDS.md](../../../../app/COMMANDS.md),
"Design presets' question and icons"); the policy commands themselves keep
their rules (a policy governs new work only).

### Design policy > A project's policy and presets

**Own presets.** An own preset is a set of the nine settings saved under a
name: at most 80 characters, no control characters, never a built-in
preset's id or label (`hybrid`, `assembly`, `part`, `defaults`, `Hybrid`,
`Assembly`, `Component`, `Custom`, in any case). The application keeps
them (the user's own) and hands them to the model for the whole process
(the bridge's `set_own_design_presets`, a JSON list of `{name, policy}`;
`project_policy::set_own_presets`). Wherever a preset is named, an own
preset's name (in any case) is taken too: `set_policy`'s and the `policy`
query's `preset`, `create_component`'s `policy`, the projects'
`new_design`'s `preset` and the bridge's `new_design_document_with`. The
project's stored presets are looked up first, then the user's. The
`policy` query's and `set_policy`'s `policy` gain `own_preset`: the name
of the own preset whose settings it has exactly, or null; the `policy`
query's `presets` lists the own presets after the built-in ones, each with
`own: true` and its `policy`. A new design of an own preset is the root
alone, active, with its settings (as Assembly and Component start); an own
preset with exactly a built-in preset's settings starts as that one.

**`create_component`'s `policy`** takes, besides the built-in presets and
the user's own, the presets the project's design policy stores by value,
by name in any case, as `set_policy` and `new_design` do; the
new component's policy is not held by the project's policy.

## Drawing Only designs

**The preset and the policy.** The preset's id is `drawing` (label
*Drawing Only*), beside `hybrid`, `assembly` and `part`, wherever a
preset is named: `DesignPreset::DrawingOnly`, a new design
(`new_design_document_from_preset`, `new_design_document_with`, a
project's `new_design`), `set_policy` and the `policy` query's `preset`,
the `presets` the `policy` query lists, a project's design policy
(`default`, `allowed`) and `project_policy::BUILT_IN`. A new design of it
is the root alone, active, with `Policy::DRAWING_ONLY`: the nine settings
false and `drawing_only` true. `drawing_only` is a field of the policy
outside the nine settings, as `movement` is: the file and an own preset
write it only while it is true; the `policy` query, the `policies` query
and the `components` query give it always (`policy.drawing_only`), and
`set_policy`'s `policy` takes it (`{"drawing_only": true}`). An owner with
it allows no `sketches`, `features` or `components` whatever those say
(`Policy::allows`): every sketch and feature placed in it is a violation,
construction planes, axes and points and assembly features too (under
`features`), and every component placed in it (under `components`). What
a linked Drawing Only design brings with its link (its base feature, its
sketches and construction geometry read with it) belongs to the link. The
refusal says it in words: "… holds drawings only (its policy): it takes
no sketches, features, construction geometry or components. Add model
geometry in the design the drawings are for, or change …'s policy."

```json
{"cmd": "set_policy", "component": "C0", "preset": "drawing"}
{"query": "linked_drawing_views", "base": "/designs/cart", "file": "/designs/cart/wiring.mitcad"}
{"cmd": "add_linked_drawing_view", "drawing": "D1", "source": "cart.mitcad", "containing": true, "source_drawing": "D1", "source_view": 1}
```

Code: `core/model/src/policy.rs` (`Policy::drawing_only`,
`DRAWING_ONLY`), `core/model/src/document/drawing_only.rs`,
`core/model/src/document/components.rs` (`insert_file_reusing`),
`core/model/src/document/bom.rs`, `bom_structure.rs`,
`core/model/src/project_policy.rs`, `core/model-api/src/policy.rs`,
`drawing_linked.rs`, `drawing_tables.rs`. Tests:
`core/model-tests/links/src/drawing_only_5815_tests.rs` (the preset
saved and opened again, its refusals through the commands and a direct
call, undo and redo, a policy change that keeps a sketch, the schematic
linked twice with four ferrules in every view, on a drawing's parts list
and in the exported rows, a quantity read with Update Link, a placement
removed, a source gone and back, an empty Component design still refused)
and `core/model-tests/drawing/src/containing_views_5815_tests.rs` (two
assemblies offered by their paths, a view of one placed, refreshed after a
saved edit, gone and back, undo and redo, saved and opened again). The
application: app/COMMANDS.md, "Drawing Only designs".

## Save targets with a shared source

The design presets and the explicit source saves (File > New Design,
`new_design_document_from_preset`, `finish_edit_in_place`'s `discard`
and `keep_pending`, the holder's Save writing the holder only) on a
source shared by two assemblies, as the tests below check them:

- **Machining one placement.** The Assembly preset's root refuses a sketch
  until `set_policy` allows sketches and features; the assembly cut then
  machines one placement only, the permission is saved with the assembly,
  and the part's file and another assembly that links it have no cut.

## Movement levels of components

**The policy's setting.** `movement` is a string beside the nine
booleans (`set_policy`, `create_component`'s `policy`, own presets, a
project's design policy): `{"movement": "joints"}`; `full` is read as
`free`, anything else is refused ("`movement` must be free, joints or
play"). A policy's JSON leaves it out while `free`; the `policy` query
always reports it (`"policy": {"movement": "free", …}`). The built-in
presets do not set it: `preset_name` ignores it (a Hybrid root with
`joints` is still `hybrid`), and `set_policy` with a built-in `preset`
keeps the component's movement; an own preset brings its own. A
project's design policy holds it as the other settings: `within` and
`beyond` order it (`free` allows more than `joints`, `joints` more than
`play`), and an enforced project policy refuses a looser movement for
the root in words ("components in the root moved freely").
