{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "policy",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/policy.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/policy.json)

Design policy

## Native reference text

Design policy

| Query | Fields | Result |
|---|---|---|
| `policy` | `component` (default: the active one), `preset` and `policy` (optional: report as if set) | `component`, `name`, `active`, `policy` (the nine settings and `preset`: `hybrid`, `part`, `assembly` or null), `settings`: per setting in the order above `setting`, `allowed`, `count`, `items` (each `type`: `sketch`, `feature` or `occurrence`, `uid`, `name`, `component`, `component_name`, `others`: `uid`, `name` of the owners on the other side); `refusals`: for each blocked containment setting the reason a new object is refused; `presets` (mitcad#3547): `hybrid`, `part`, `assembly`, each `preset` and `conflicts`, the blocked settings of that preset the owner's present objects would break, each `setting` and `count` (empty: the preset fits the owner as it is) |

### Feature definitions > pattern_at_points

Preview adds `anchor:{point:[x,y,z],world:[x,y,z],mode,policy}` and the normal
pattern `elements` (identity first). `mode` is `automatic` or `selected`; `policy`
is `component_origins`, `hole_placements`, `thread_faces`, `source_bounds` or `selected_point`.
`instances:[{body,occurrence,transform,visible}]` lists added occurrence/body pairs
with 4×4 world-transform rows. `removed_instances:[{body,occurrence}]` removes
existing pairs during an edit preview; unchanged shared body IDs stay in `bodies`.

### Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `create_component` | `name` (optional), `transform` (optional), `activate` (default true), `policy` (optional: a preset name or settings, [Design policy](commands-2.md#design-policy)) | `component`, `occurrence`, `name`; `placed_in`, `instead_of`, `placement_warning` when it went beside an active component that takes no components ([Design policy](commands-2.md#design-policy)) |
| `components_from_bodies` | `bodies` | `components`: `feature`, `component`, `name` |
| `activate_component` | `component` (uid or name; `C0` the root), `opening` (default false: one undo step; true: as the document opens, mitcad#426, with no undo step and no new revision, so the document stays as modified as it was and nothing is recomputed; the application activates again the component a design read from a file stores as active, mitcad#1678, which checks it can still be active, and the root of an import) | `component`; with `opening` also `previous`, the component that was active |
| `rename_component` | `component`, `name` (unique); or `formula` instead of `name`: a text formula the name follows ([Names by formulas](#names-by-formulas-mitcad3861)) | `renamed_body`: `uid`, `name` of the body renamed with it, or null (always null with `formula`); with `formula` also `name` |
| `ground_occurrence` | `occurrence`, `grounded` (default true) | |
| `set_occurrence_flexible` | `occurrence`, `flexible` (default true) | `flexible`; its component's joints move in its parent for it alone, and its free parts are placed there by the parent's joints alone ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `set_occurrence_visible` | `occurrence`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |
| `set_occurrence_transform` | `occurrence`, `transform`, `capture` (default false) | `feature`: the capture, or null |
| `copy_occurrence` | `occurrence`, `transform` (optional) | `occurrence`, `name` |
| `paste_new` | `occurrence`, `transform` (optional) | `component`, `occurrence`, `name` |
| `delete_occurrence` | `occurrence` | `deleted`: features; `notices` for the cut-scope exclusions it dropped. What a joint that goes with it placed stays where it is (mitcad#1811), a move of it on the timeline taken into account |
| `insert_component` | `path` or `library` ([Component libraries](commands-2.md#library-parts)), `link` (default true), `transform`, `name`, `base` (directory of relative paths), `mount` (placed by a mount frame instead of `transform`, [Mount frames](commands-2.md#mount-frames)), `parameters` (linked with options, [Options of inserted components](commands-2.md#options-of-inserted-components)), `config` (with `path`, linked: a row of the design's configuration table, alone or with `parameters`; an unknown row is refused with the rows; not with `library`, whose row is `library.config`), `copy_into_project` (default false: a linked file outside the project copied into it first, [Linked designs from outside the project](commands-2.md#linked-designs-from-outside-the-project-mitcad1719)) | `component`, `occurrence`, `name`, `bodies` (the new component's), `frames` (its mount frames: `name`, `kind`, `joint`, `pitch`, `cells`, `footprint`, `feature` (the joint origin), `occurrence`), `joint` and `joint_name` (a mount placement's, else null), `mount` (what the placement did, as `mount_preview` answers); with `parameters` also `moves` and `refused`; with `copy_into_project` also `copied` |
| `update_links` | `base` (optional) | `messages` |
| `reparent_occurrence` | `occurrence` (path from the root), `parent` (path; empty: the root), `with` (more paths of the same parent that go along, mitcad#1847) | see [Moving an occurrence to another parent](commands-2.md#moving-an-occurrence-to-another-parent) |

| Query | Fields | Result |
|---|---|---|
| `components` | | `active`; `design_preset` (`hybrid`, `assembly`, `part` or null, [Design presets of new and closed designs](#design-presets-of-new-and-closed-designs-mitcad3547)); `components` (the root first): `uid`, `name`, `created_by`, `link` (path), `library` (a library part's record, or null), `features`, `bodies`, `occurrences` (count), `policy` ([Design policy](commands-2.md#design-policy)); `occurrences`: the tree from the root, each `uid`, `name`, `path`, `component`, `transform` (rows, in the parent, at the marker), `world` (4x4 into the design; inside a flexible occurrence where it is for that one), `grounded`, `visible`, `children`; a flexible occurrence also `flexible` and `joint_values` ([Flexible subassemblies](#flexible-subassemblies-mitcad1793)) |
| `instances` | `properties`, `hidden` (default false) | the bodies as placed: `path` (occurrence uids), `occurrence` (path name, empty for the root's), `component`, `component_name`, `body`, `name`, `visible`, `transform` (4x4); with `properties` the placed body's `volume`, `area`, `center`, `bbox` |

## Material targets

- `source_edits`: the root follows the Assembly preset (`policy`'s
  `preset` `assembly`): a linked design's materials are edited in that
  design (Edit in Place, Open Linked Design), not overridden here.

## Design presets of new and closed designs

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
why the others do not ([app/COMMANDS.md](../../../app/COMMANDS.md),
"Design presets' question and icons"); the policy commands themselves keep
their rules (a policy governs new work only).

## Design policy

**New designs** (`Document::new_design`, the bridge's
`new_design_document`, File > New, MCP's `document_create` and the live
`document_new`, a project's `new_design`) start with the root and an empty component `Component1`,
active, both with the general defaults (mitcad#421): the first sketch or
feature goes into Component1, Component1 takes components, and a
component's sketches may lie on Component1's faces. Component1 is named
as any new component is (`Component1`, `Component2`, …; mitcad#711):
designs made before keep their `Part1`, as the name is stored in the
file. Neither policy is stored, as they are the defaults. They are in
millimetres unless made in another unit (`Document::new_design_in`,
[New designs in other units](#new-designs-in-other-units)). That is the
Hybrid preset's start; the Assembly and Component presets start
otherwise ([Design presets of new and closed designs](commands.md#design-presets-of-new-and-closed-designs-mitcad3547)). `Document::new`
(and so the importers and `mitcad-cli`) has the
general defaults everywhere. Components get the general defaults when
made (`create_component` takes `policy`, a preset name or settings; the
application's New Component, the command and the browser's, gives none);
copies (Paste New, Make Unique, an unlinked insert) keep their source's
policy and an inserted design brings its root's; a new component that Move Features
into a Component makes keeps the link settings of the owner the features
came from, with containment allowed.

**Existing designs** (mitcad#421). The file format did not change. A
stored policy (`root_policy`, a component's `policy`: written whenever it
differed from the general defaults of its time, so every `part` and
`assembly` and every changed setting) keeps its values. An owner without
a stored policy reads the general defaults of now, everything allowed:
the root and Part1 of a design made before mitcad#421 kept the presets
they were saved with, and an attachment that broke the old defaults
(`attach_to_others` and `attachments_from_others` false) is no longer a
violation. Nothing is recomputed, moved or detached when a design is
opened; the policy governs new actions only.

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
setting except, when stored before mitcad#293, the two first-sketch
settings, which then read as on). The application leaves denied geometry
out of sketch-plane picking and its hover highlight
([app/COMMANDS.md](../../../app/COMMANDS.md), "Design policy").
`set_policy` is an MCP model command and the three queries are MCP
read-only queries. Tests: `core/model-tests/assembly/src/policy_tests.rs`.
