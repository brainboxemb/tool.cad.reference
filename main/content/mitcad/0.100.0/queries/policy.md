{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "policy",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/policy.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/policy.json)

Design policy

## Upstream example (not replay-verified)

```json
{
  "component": "C2",
  "preset": "part",
  "query": "policy"
}
```

## Native reference text

Design policy

| Query | Fields | Result |
|---|---|---|
| `policy` | `component` (default: the active one), `preset` and `policy` (optional: report as if set) | `component`, `name`, `active`, `policy` (the nine settings and `preset`: `hybrid`, `part`, `assembly` or null), `settings`: per setting in the order above `setting`, `allowed`, `count`, `items` (each `type`: `sketch`, `feature` or `occurrence`, `uid`, `name`, `component`, `component_name`, `others`: `uid`, `name` of the owners on the other side); `refusals`: for each blocked containment setting the reason a new object is refused; `presets`: `hybrid`, `part`, `assembly`, each `preset` and `conflicts`, the blocked settings of that preset the owner's present objects would break, each `setting` and `count` (empty: the preset fits the owner as it is) |

## Queries

Other queries: `sketch` ([Sketch queries](sketch-geometry.md#sketch-queries)),
[analysis](construction-measure.md), [components](assemblies.md#component-commands-and-queries),
`dxf_info` ([DXF](import-export.md#dxf-into-sketches)), `cache` ([Caches](#caches)),
`tangent_chains` ([Tangent chains](#tangent-chains)), `placement_features`
([Features that insert, move or
join](#features-that-insert-move-or-join)), `discard_history`
([Discard History](#discard-history)), `feature_inputs` ([Feature
inputs](#feature-inputs)), `policy`, `policies`, `sketch_supports`
([Design policy](#design-policy)), `project_policy` ([A project's policy
and presets](#a-projects-policy-and-presets)), `measurements` and
`annotations`
([Measurement objects](construction-measure.md#measurement-objects), [Annotations](drawing-annotations.md#annotations)).

## Design policy

**New designs** (`Document::new_design`, the bridge's
`new_design_document`, File > New, MCP's `document_create` and the live
`document_new`, a project's `new_design`) start with the root and an empty component `Component1`,
active, both with the general defaults: the first sketch or
feature goes into Component1, Component1 takes components, and a
component's sketches may lie on Component1's faces. Component1 is named
as any new component is (`Component1`, `Component2`, …); a design file
keeps the name it stores (`Part1` in older designs). Neither policy is stored, as they are the defaults. They are in
millimetres unless made in another unit (`Document::new_design_in`,
[New designs in other units](#new-designs-in-other-units)). That is the
Hybrid preset's start; the Assembly and Component presets start
otherwise ([Presets of new and closed designs](#presets-of-new-and-closed-designs)). `Document::new`
(and so the importers and `mitcad-cli`) has the
general defaults everywhere. Components get the general defaults when
made (`create_component` takes `policy`, a preset name or settings; the
application's New Component, the command and the browser's, gives none);
copies (Paste New, Make Unique, an unlinked insert) keep their source's
policy and an inserted design brings its root's; a new component that Move Features
into a Component makes keeps the link settings of the owner the features
came from, with containment allowed.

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

**Designs opened.** A stored policy (`root_policy`, a component's
`policy`: written whenever it differs from the general defaults, so every
`part` and `assembly` and every changed setting) keeps its values. An
owner without a stored policy reads the general defaults, everything
allowed, also in a design file written when other defaults held: such a
design's root and first component keep the presets stored with them, and
an attachment that broke those defaults (`attach_to_others` and
`attachments_from_others` false) is no violation. Nothing is recomputed,
moved or detached when a design is opened; the policy governs new
actions only.

| Command | Fields | Result |
|---|---|---|
| `set_policy` | `component` (uid or name; the active one when left out), `preset` (optional, applied first), `policy` (optional: settings to change, the others stay) | `component`, `policy` |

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

**Closed designs** (`file::design_preset_of_text`, `design_preset_of_file`;
the bridge's `design_preset_of_file(path)`: the id, empty for a custom
layout, an error for a file that cannot be read or is no design file) are
read from the file's saved `root_policy`, `components` (their `policy`),
`occurrences` (`component`, `parent`) and the features' `component`, with
nothing else of the file checked, nothing loaded and nothing computed, so
that the design lists can show it for every design on a reading thread. A
file of version 1, or one without components, is the root alone with the
general defaults: Hybrid.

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

| Command | Fields | Result |
|---|---|---|
| `set_project_policy` | `policy` (the project's `design_policy`, or null: none) | as the `project_policy` query |

| Query | Fields | Result |
|---|---|---|
| `project_policy` | | `policy` (the project's design policy with its `summary`, `Assembly, enforced: Assembly or Component` or `Assembly (soft)`, or null), `preset` (the root's: a built-in id, an own preset's name, or null), `preset_label`, `fits` (false only for a root that does not match an enforced policy) |

The `policy` query of the root under a project's policy adds
`project_policy`: `enforced`, `default`, `allowed`, `allowed_text`, `fits`
and `refusal` (why the settings asked would be refused, or null); each of
its `presets` has `project_allowed` and `project_refusal`.

**The designs that do not match** (`design_policy_report`, a command of
Local and Cloud projects): `policy` (with its `summary`, or null),
`designs` (how many design files the project holds), `not_matching`,
`designs_not_matching` (each `path`, its root's `preset` and
`preset_label`; sorted by path, at most 1000 named) and `unreadable`
(`path`, `problem`). Soft or no policy: none. Nothing is rewritten.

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

#### Feature definitions > Patterns > pattern_at_points

The preview adds `anchor`, `{"point": [x, y, z], "world": [x, y, z],
"mode", "policy"}` (the point in the feature's coordinates, `world` in
the context occurrence's; `mode` `automatic` or `selected`; `policy`
`component_origins`, `hole_placements`, `thread_faces`, `source_bounds`
or `selected_point`), and the patterns' `elements` (identity first).
`instances` (`[{body, occurrence, transform, visible}]`) lists the added
occurrence and body pairs with their 4×4 world transforms by rows;
`removed_instances` (`[{body, occurrence}]`) the pairs an edit's preview
removes; unchanged shared body ids stay in `bodies`.

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional; default the next `Component<n>`), `transform` (optional; default the identity), `activate` (default true), `policy` (optional: a preset name, built in (`hybrid`, `part`, `assembly`), stored by the project's design policy or the user's own, or an object of settings over the general defaults; the general defaults when left out; [Design policy](core.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](core.md#design-policy)); `first` (true) when it is the only occurrence of the component it went into ([The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) |
| `components_from_bodies` | `bodies` (body uids) | `components`, one per body: `feature` (its `component_from_bodies`), `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, with no undo step and no new revision, see [Activating and renaming components](#activating-and-renaming-components)) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component` (uid or name), `name` (unique); or `formula` instead of `name` (not both): a text formula the name follows ([Names by formulas](core.md#names-by-formulas)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true; false frees it) | none |
| `set_occurrence_visible` | `occurrence`, and `visible` or `expression` (one of the two): `expression` is a condition the occurrence is shown while it holds (`Holes == 'Yes'`, `w > 40 mm`), `""` removes it ([Bindings](core.md#bindings-values-from-expressions)) | none; undo step `Hide Plate:1` / `Show Plate:1`, with `expression` `Show Board:1 When` |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false: its own placement; true: a `capture_position` feature at the marker) | `feature`: the capture, or null |
| `fold_occurrence_move` | `feature` (a `move_occurrence` feature) | `deleted`: the Move; `occurrences`: each component it moved, `occurrence`, `name`, `transform` (its own placement now, rows); undo step `Keep as Placement: Move1` |
| `copy_occurrence` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional; default where the copied one is in its parent) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is, with what is joined to it, a move of it on the timeline taken into account ([What stays when a joint goes](#occurrences-and-placements-in-commands)) |
| `insert_component` | `path` (a design file) or `library` (a library's component: `id`, `url` (left out: any installed library of that id), `rev` (a tag or a commit; left out: the newest installed), `component`, `config` (the row to start from; left out: the design's default row), `standard` (the standard it is named by when its row names several); [Library parts](linked-designs.md#library-parts)), `link` (default true: linked, read only; false: a copy of its design with its history), `transform` (default at the origin), `name` (default, linked: the design's component name, else the file's name, [The names of linked components](linked-designs.md#the-names-of-linked-components); a copy: the file's name; a library's component: its designation), `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](linked-designs.md#mount-frames)), `modeled_threads` (default false; a library's component: its threads modeled, [Modeled Threads](linked-designs.md#modeled-threads-of-a-library-component)), `parameters` (linked with options: {option: a number (mm or rad), `true`/`false` for a boolean option (1/0), a text option's text, or an expression of this design's parameters}; `{}` still makes a component whose options can be set later; [Options of inserted components](parameters.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone (as `parameters: {}`) or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `parts` (chosen parts of a design file: `occurrences`, paths from the design's root, and `bodies`, uids of its root's bodies; [Linked parts of a design](linked-designs.md#linked-parts-of-a-design); with `"link": false` a copy of those parts, [Copy and Paste of bodies between designs](solid-features.md#paste_bodies)), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](linked-designs.md#linked-designs-from-outside-the-project)), `show_origins` (the new component's origin and joint origins shown; left out: hidden for a library's component, shown for a design file's), `ground_first` (default false; the application's interactive inserts: a free placement into an active component with no occurrences yet is grounded as the base, [The first inserted occurrence grounded](#the-first-inserted-occurrence-grounded)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); for a component with options (`parameters` or `config`) also `moves`, `refused` and `reused`; a link to chosen parts also `parts` (`occurrences`, `bodies`, `names`, as [Linked parts of a design](linked-designs.md#linked-parts-of-a-design) gives them); with `copy_into_project` also `copied`; `first` (true) when it is a free placement into an active component that had no occurrences; `grounded` (`occurrence`, `name`) when `ground_first` grounded it; with `modeled_threads` `cosmetic_threads` (how many of its threads stay cosmetic) and, with any, `cosmetic_threads_message` |

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Presets of new and closed designs](core.md#presets-of-new-and-closed-designs)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](core.md#design-policy)), and where they apply `color` (the chosen palette slot, left out for the automatic color, [A component's chosen color](#a-components-chosen-color)), `has_options` (true: options to change, [Options of inserted components in the components query](#options-of-inserted-components-in-the-components-query)), `per_occurrence` ({parameter: text}: a component with options whose source keeps values per occurrence), `variants` (a component with variants: `name`, the Browser entry's; `components`, the family in the design's order), `link_options` (`config`, `parameters`, `row`, `closed`, `error`: [Rows of a design without components](#rows-of-a-design-without-components)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; where they apply `folder` ([Folders of a component's occurrences](#folders-of-a-components-occurrences)), `machined` ([Assembly cuts](#assembly-cuts)), `visible_when`, `dependencies` and `warnings` (a visibility that follows a condition, [Bindings](core.md#bindings-values-from-expressions)); a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies)) |
| `instances` | `properties` (default false), `hidden` (default false: hidden placements are left out), `shown` (default false: only the placements the view shows, visible and, while something is isolated, in the isolation; not with `hidden`) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); a piece of a machined occurrence also `machined_from` ([Assembly cuts](#assembly-cuts)); with `properties` the placed body's `volume`, `area`, `center`, `bbox` (`min`, `max`) |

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

**Existing moves stay.** Moves and Captured Positions that a component
holds while its movement is not `free` are listed by the `policy` query
under `"movement": {"value": "joints", "count": 1, "items": [{"type",
"uid", "name", "component", "component_name", "others"}]}` and counted in
`policies`' violation counts; nothing removes them, and they recompute
unchanged.

### Materials > Material targets

- `source_edits`: the root follows the Assembly preset (`policy`'s
  `preset` `assembly`): a linked design's materials are edited in that
  design (Edit in Place, Open Linked Design), not overridden here.
