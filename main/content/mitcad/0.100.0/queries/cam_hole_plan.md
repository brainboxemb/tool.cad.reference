{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cam_hole_plan",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cam_hole_plan.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cam_hole_plan.json)

CAM: setups, operations and machines \> CAM setup and operation queries

## Upstream example (not replay-verified)

```json
{
  "max": 12,
  "min": 3,
  "query": "cam_hole_plan",
  "setup": 1
}
```

## Native reference text

CAM: setups, operations and machines > CAM setup and operation queries

| Query | Fields | Result |
|---|---|---|
| `cam_hole_plan` | `setup` (a milling setup), `min`, `max` (the diameters taken), `tool_search`, `spot` (Spot + Drill; on when left out), `spot_diameter` (the smallest drill's when left out), `skip_groups` (group indices unticked), `tools` (`[{group, tool}]`: a group's tool chosen by its machine number), `spot_tool`, `tap` (tap the tapped groups after their drills; on when left out), `tap_clearance` (mm a tap keeps above a blind hole's bottom; left out, at least three pitches above the last of the hole's full width), `material` (the material a made tool's speeds are for when the setup has none; the setup is not changed) | `{rows, spot, tools, operations, message}`: Make Hole Operations' plan ([Make Hole Operations](#make-hole-operations)); the design is unchanged. Refused on a lathe setup ("Make Hole Operations is for a mill setup: a lathe setup drills on its axis.") |

### CAM: Drill and holes > Make Hole Operations

`cam_hole_plan` gives Make Hole Operations' plan for a milling setup,
ready for `cam_operation_add`; nothing is changed:

- `rows`: the setup's holes in groups (as `cam_holes`' `groups`) within
  `min` and `max`, each `{group, count, holes, diameter, drill_diameter,
  thread, depth, end, top, steps, tool, ticked, number, reason, note,
  bore, operation}`:
  `drill_diameter` the diameter its drill is chosen for (a tapped group's
  tap drill, 17.473 for 1/2-14 NPT, as the `thread_sizes` query's
  `tap_drill`), `tool` the drill the rule of `cam_holes`' `tool_search`
  picks for it, `number` the machine's tool number when the
  tool is the setup's or the machine's (or the one chosen in `tools`),
  `ticked` false for a group in `skip_groups` or with a `reason` it is not
  drilled here ("Partial holes (cut open at an edge): not drilled here.",
  "Not open from this setup's side.", "No drill this large (the largest
  searched is Ø…): use a Pocket or a Helical Bore."), `bore` the end mill
  at hand that bores the group and `operation` `helical_bore` when it is
  planned so ([Helical Bore in Make Hole
  Operations](#helical-bore-in-make-hole-operations)), `note` for a tapped group
  ("…: tap drill only, tapping later.") or a stepped one ("Stepped
  (counterbore Ø…): drilled only, the counterbore later.").

- `operations`: one Spot for the ticked groups at each top (with `spot`,
  to the Spot Diameter), before them, then one Drill a group, kept to it
  by its Hole Selection (`same_diameter`, or `same_thread` when tapped,
  with `same_depth` and `same_top`), drills of one tool together; a group
  without a tool gets an operation without one (tool 0), flagged.

- `spot`: the Spot's tool, `{pick, short, make, diameter, depth, number,
  stock_above, left_out, flute_needed, message}` (`null` without a Spot):
  `pick` the tool chosen (a spot drill at hand, a chamfer mill at hand,
  then the libraries'), `depth` its cone's depth for the Spot Diameter,
  `number` the machine number the Spot takes; `tools`: the tools to put in
  the machine first (`{machine, tool, from, words}`): a crib's or a
  library's pick as it is, else one made to the holes, its name saying to
  check it. A new tool without speeds gets the calculator's for the
  setup's stock material (or `material`), flood.

- `message`: in words ("No holes to drill in this setup's range.", "3
  operations for 2 groups of holes. 1 tool put in the machine, 1 of them
  made to the holes: check it before posting.", and, with no Stock
  Material, what the made tools' speeds are for).

### CAM: Helical Bore > Helical Bore in Make Hole Operations

In `cam_hole_plan` a group without a thread that no drill at hand fits has
`bore`: `{number, name, from, place, diameter}`, the end mill of the setup
or the machine that bores it (the widest up to 0.8 of the hole, else the
widest that fits, reaching the floor). The group is planned as a Helical
Bore (`operation: "helical_bore"`, named `Bore Ø…`, with a finishing pass,
each hole to its own bottom) when `tools` chooses an end mill for it, and
without a choice when its holes are larger than every drill. It gets no
Spot.
