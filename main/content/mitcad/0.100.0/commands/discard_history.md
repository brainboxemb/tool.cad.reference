{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "discard_history",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/discard_history.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/discard_history.json)

Discard History

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/discard_history.json)

## Native command JSON Schema

Discard History: the bodies a component's timeline leaves become bodies of one new base feature and the sketches, construction geometry and modeling features that made them are removed; what refers to the bodies follows them. Linked and library components are refused; BUILD parts and sheet metal bodies keep their features. With flatten, the bodies of the visible occurrences inside become the component's own and those occurrences go. One undo step; the discard\_history query tells what it would do first. Result: the plan carried out (counts, lost, left\_alone). Its reference: model\_reference \{"command": "discard\_history"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "discard_history" ` | Yes |  |  |
| ` component ` | ` string ` | No | The component by uid (C3) or name; empty or left out: the design's root |  |
| ` flatten ` | ` boolean ` | No | Also take in the bodies of every visible occurrence inside, placed as they are now | default: ` false ` |
| ` one_body_per_component ` | ` boolean ` | No | With flatten: each placed component's bodies as one body | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "discard_history",
    "component": "Part"
  },
  {
    "cmd": "discard_history",
    "flatten": true,
    "one_body_per_component": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Discard History: the bodies a component's timeline leaves become bodies of one new base feature and the sketches, construction geometry and modeling features that made them are removed; what refers to the bodies follows them. Linked and library components are refused; BUILD parts and sheet metal bodies keep their features. With flatten, the bodies of the visible occurrences inside become the component's own and those occurrences go. One undo step; the discard_history query tells what it would do first. Result: the plan carried out (counts, lost, left_alone). Its reference: model_reference {\"command\": \"discard_history\"}.",
  "examples": [
    {
      "cmd": "discard_history",
      "component": "Part"
    },
    {
      "cmd": "discard_history",
      "flatten": true,
      "one_body_per_component": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "discard_history"
    },
    "component": {
      "description": "The component by uid (C3) or name; empty or left out: the design's root",
      "type": "string"
    },
    "flatten": {
      "default": false,
      "description": "Also take in the bodies of every visible occurrence inside, placed as they are now",
      "type": "boolean"
    },
    "one_body_per_component": {
      "default": false,
      "description": "With flatten: each placed component's bodies as one body",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "discard_history",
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

Discard History

| Command | Fields | Result |
|---|---|---|
| `discard_history` | `component` (uid or name; left out or empty: the root), `flatten` (default false), `one_body_per_component` (default false, with `flatten`) | the plan it carried out: the query's fields without `blocked`; one undo step `Discard History of <name>` |

## Discard History

```json
{"cmd": "discard_history", "component": "Bracket"}
{"cmd": "discard_history", "flatten": true, "one_body_per_component": true}
{"query": "discard_history", "component": "C3", "flatten": false}
→ {"component": "C3", "name": "Bracket", "features": 4, "sketches": 1, "construction": 2,
   "assembly_features": 0, "suppressed": 0, "after_marker": 0, "new_bodies": 6,
   "kept_bodies": 1, "components": 0, "occurrences": 0, "sheet_bodies": 0,
   "build_parts": 0, "kept_components": 0,
   "lost": "Removed: features (4), sketches (1) and construction planes, axes and points (2). Bodies without history: made now (6), kept as they are (1).",
   "left_alone": null, "blocked": null}
```

| Query | Fields | Result |
|---|---|---|
| `discard_history` | as the command's | `component`, `name`, `features`, `sketches`, `construction`, `assembly_features`, `suppressed`, `after_marker`, `new_bodies`, `kept_bodies`, `components`, `occurrences`, `sheet_bodies`, `build_parts`, `kept_components` (counts), `lost` (what goes, in words), `left_alone` (in words, or null), `blocked` (why the command cannot run, in words, or null); changes nothing |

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

## Directions of a moved body

| What turns the body | The directions |
|---|---|
| [`move`](#move) without `copy` | turn with it |
| [`align`](#align) | turn with it |
| [`body_transfer`](assemblies.md#body-transfers-body_transfer) | are converted with it into the other component's coordinates |
| [`reorient_design`](#what-reorient-design-rewrites) | turn with it, also those of an imported body |
| [`scale`](#scale), and what changes a body without moving it | stay |
| a `move` with `copy`, a pattern, a mirror | stay on the body; the copies have none of their own |
| a move of its component (`move_occurrence`, a joint) | stay, as the body does in its component |
| `move_to_component` into an existing component placed otherwise | are converted with the body into that component's coordinates |
| `discard_history` with `flatten`, `save_component_as_design` with `replace`, of a part placed turned | the new body's are turned as its shape is |

## Component links in copies and moves

- **What is kept beside the timeline follows a component into its own
  design** (Replace with a link) and into its new bodies (`discard_history`,
  with `flatten` too): print plates, comments, selection sets, decals,
  drawings with their hatch choices and the links between their views, image
  references, the direction of gravity, the bodies, faces and edges the CAM
  picks, mass overrides, View › Show per occurrence, Isolate and the light
  bulbs of Display States, unselectable items, the shown origins of
  occurrences, analyses, explode views, contact sets and
  simulation studies. They follow the same
  way where Replace Component, a linked design read again or an edit of an
  extrusion's sides renames faces and bodies. Where the occurrences placed
  in the component go, because their bodies are the component's now:
  - an image keeps its place in the design, also one on an origin plane of
    a part that goes, which becomes a fixed plane there. So do an image on a
    construction plane, a CAM setup's work zero and axes and the source of
    gravity on a sketch or construction geometry: they become fixed geometry
    where they were, also when the part is placed outside the component too
    and only the placement they were picked at goes. The single points of
    CAM operations on a sketch point or a construction point do the same: a
    hole, an entry, predrill or tab position, a Round Finishing's center and
    the place of a typed text. Outlines (a sketch, its regions and curves)
    are not kept;
  - a measured center and inertia are rewritten in the component's
    coordinates. An override of an occurrence is on the one body it gave,
    and one of a component on the body each of its occurrences gave; one
    of an occurrence that gave several, or of one of several bodies made
    one, goes;
  - a hatch choice of an occurrence is one of each body it gave, and one of
    each linked component in it that stays placed (Flatten), which keeps
    what was chosen for it itself;
  - surface or mesh bodies hidden in an occurrence stay hidden at the
    component when all its bodies of that kind were; else they show, so
    that none shown before is hidden;
  - an isolated occurrence, and one picked whole for a minimum distance or
    as an obstacle, is the bodies it gave;
  - a Display State shows each new body when it showed what the body is made
    of: by its light bulb, those of the occurrences above it and the Bodies
    folder it was in;
  - the display shows the bodies it showed. When the component's own Bodies
    folder is closed by its eye and a part placed in it was shown, the
    folder opens and the component's own bodies are hidden by their light
    bulbs; a body of a part whose Bodies folder was closed is hidden by its
    light bulb. A body made of several (`one_body_per_component`) is shown
    when one of them had its light bulb on;
  - an occurrence that was unselectable is the bodies it gave, each
    unselectable at the component's occurrence, and the eye of its origin
    goes with it;
  - a step of an explode view of the component moves the bodies the
    occurrence gave. In a view of an assembly above, a step that moved
    everything in the component moves its occurrence, and one that moved
    only some of it the bodies those parts gave, at that occurrence
    ([Explode views and edits of the design](#explode-views-and-edits-of-the-design));
  - an origin plane or axis of a part that goes, a sketch line and
    construction geometry that an analysis, an explode view or a study takes
    a plane, an axis or a direction from become fixed geometry where they
    were;
  - a linked, library, BUILD or sheet metal component that Flatten keeps
    placed has an occurrence for each of its placements, and what was kept
    about one placement is about that one: hatch choices, Isolate,
    unselectable items, contact sets, steps of explode views, the kinds
    View › Show hides in it or in an occurrence above it, and the joint
    values of motion studies and Assembly Positions.

## Simulation studies in copies and moves

A study names bodies with the occurrences they are studied at, and faces,
edges and vertices without one. All of it follows the commands that change
those, so that the study goes on being about the same parts of the design:

- **Replace with a link** (`save_component_as_design` with `replace`) and
  **Discard History** (`discard_history`): the study names the component's
  new bodies and their faces. A direction, an axis or a liquid's surface taken from
  an origin, a sketch line or construction geometry that goes is fixed
  where it was, also when only the placement it was read at goes and its part
  is placed elsewhere too. A coordinate system that goes, or whose
  component's first placement does, is given up for the axes of
  the component's occurrence, or the design's when the component is the
  design itself, and the load's or support's numbers are turned into those,
  so that it acts as before. A load on an area whose sketch goes keeps the
  exact curves of its profiles as the area's `outline`, where they were,
  so it acts on the same part of the same body.
