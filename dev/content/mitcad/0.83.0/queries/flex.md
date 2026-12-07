{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "flex",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/flex.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/flex.json)

Flex \> Queries

## Native reference text

Flex > Queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid`; `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`); `frames` (default false) | below |

## Flex

A Flex item is a flexible item laid through the model: a wire, a cable, a
hose, a flat cable, a strip, a belt. It is a feature type of its own,
`flex`, with its own commands (`flex.*`) and queries (`flex`,
`flex_items`, `end_ports`, `flex_types`). What is stored is the item (its
type's data), the nodes and the options; the **route** between the nodes
is derived on every evaluation: the shortest one that passes through no
body and stays within the item's bend radius, along the surfaces the
nodes lie on. A route with problems still makes the solid, with warnings
whose places show where. Code: `core/model-base/src/flex.rs` (the stored
type and the kernel's inputs and results), `core/model/src/features/flex.rs`
(the feature), `core/model/src/document/flex.rs` (its results and edits),
`core/model-api/src/flex.rs` (commands and queries),
`core/model/src/flex_library.rs` (the library of types),
`geometry/include/mitcad/geometry/flex.hpp` (routing, the solid, end
ports).

### Flex > The `flex` feature

- `fixed_length`: a value (slot `fixed_length`): the item is that long.
  Longer than the route, with a [direction of gravity](#gravity-mitcad1713)
  in the design, its slack hangs that way (*Hanging slack* below);
  without one the route is not changed and the `flex` query reports
  `slack`, the fixed length less the routed one. Shorter than the route,
  the item warns `too_short`.

- `length`: the item's own reference parameter (slot `length`), which
  every evaluation sets to the route's length: a driven parameter
  (`kind` `reference`, comment `Flex1 length (driven)`) that expressions
  and later features use, and that nothing sets. Left out of a
  definition, the item keeps the one it has or gets a new one with the
  next free name; the `flex` query names it (`length_parameter`). A
  parameter that is not the item's own is refused.

### Flex > Warnings, not failures

A lost node keeps its last place (`at`) as a free node until it is
attached again (`flex.attach_node`). The `flex` query's `problems` give
agents the detail the messages leave out: each problem's `kind`, the
stretch of the route (`from` and `to`, millimetres along it), the node
(`node`) and what it was attached to (`was`) for a lost one, the body it
passes through (`body`), and its `places`.

Only what leaves no item at all is an error: a definition refused as
above, or a solid the kernel cannot build along the route; the route and
its nodes are then still given by the `flex` query, so the nodes can be
moved.

### Flex > Commands

The item is made with `add_feature` and a `flex` definition, and may be
changed whole with `edit_feature`; both have their preview
([Preview](commands.md#preview)), which the `flex` query reads with `"preview":
true` for the route under the pointer. For pointer moves and node
drags the previewed definition carries `"route_only": true`: the nodes
are placed and the route is worked out (by the same router, with what
it keeps between calls), and no solid is built, so the preview has no
body and costs the route alone. That route is a quicker, rougher one:
its points at the coarser steps only, with fewer of the passes that bend
it within its limits (the item, and its preview without `route_only`,
take the full route). The `flex` query's `preview` then gives
the nodes, the polyline, the frames, the length and the problems with
their places. `route_only` is refused in a command that is not a
preview. The `flex.*` commands change one
thing each, as one undo step (`Edit Flex1`), and answer with the item as
it is now: `flex` (its uid), `node` (the node made or changed), `nodes`
(the ids in order), `length` and `warnings`.

| Command | Fields | Result |
|---|---|---|
| `flex.add_node` | `flex` (the feature's uid), `at` [x, y, z], `on` or `port` (optional, as a node's); with `occurrence` and `context` for geometry of another component, `twist` (optional), `place`: `"end"` (default: after the last node, the item grows), `"start"` (before the first) or `{"after": "n2"}` (between that node and the next) | `node` the new id |
| `flex.move_node` | `flex`, `node`, `at` [x, y, z] | the node put there: a free node at the point, an attached one at the point of its face, edge or point nearest to it (its attachment stays) |
| `flex.attach_node` | `flex`, `node`, one of `on` (a reference), `port` (a cap face) or `"free": true`; `at` (optional: where on the new face or edge; left out, where the node is now) | the node attached to that instead, or free in space where it is |
| `flex.delete_node` | `flex`, `node` | the route goes straight from the node before to the node after; refused when two nodes would not be left |
| `flex.set_twist` | `flex`, `node`, `twist` (radians) | |
| `flex.set_item` | `flex`, and what changes: `item` (the whole item, as in the definition) or `type` (the id of a [Flex type](#flex-types), copied into the item: a built-in one, or with `library` (`user`, `project`; `project` then the project's folder) one of that library), `profile` (`null`: the item's own section again), `bend_radius`, `bend_radius_edge`, `fixed_length` (values; `null` takes one away) | |

**Through the design's changes.** A node on another component's
geometry follows when its occurrence moves, and its links follow when
features or components are moved, copied (Paste New), reparented or
saved as a design of their own (nodes on geometry left outside become
free nodes where they are). Reorient Design turns the nodes' places.
An item before the timeline marker's position that is rolled back
keeps its definition; the `flex` query then gives `status`
`rolled_back` without a route.

### Flex > Queries

The `flex` query's answer, lengths in millimetres, points in the
feature's component:

```json
{"uid": "F7", "name": "Flex1", "status": "ok",
 "item": {"name": "Hose 10", "section": {"type": "round", "diameter": 10}, "wall": 1.5, "bend_radius": 30},
 "bend_radius": 30, "bend_radius_edge": null,
 "length": 143.2, "length_parameter": "d7", "fixed_length": null, "slack": null,
 "nodes": [{"id": "n1", "point": [0, 0, 40], "normal": null, "along": 0,
            "support": "port", "ref": {"body": "F2.b0", "face": "F2:end"},
            "lost": false, "twist": 0}, …],
 "smallest_bend": {"radius": 31.4, "along": 62.0, "point": [58, 10, 9]}, "smallest_bend_edge": null,
 "polyline": [[0, 0, 40], …],
 "frames": [{"along": 0, "point": […], "tangent": […], "normal": […]}, …],
 "runs": [{"from": 21.5, "to": 58.0, "body": "F3.b0", "face": "F3:top"}, …],
 "problems": [{"kind": "bend_too_tight", "message": "the item bends more tightly than its bend radius allows",
               "from": 60.1, "to": 66.4, "places": [{"kind": "point", "at": […]}]}]}
```

- `status`: as a feature has it (`ok`, `error` with the `error` when no
  item was made, `suppressed`, `rolled_back`), or `preview` for the
  previewed definition; the fields below are given whenever the nodes
  were placed, the route's when a route was found. The previewed one has
  no `uid`, `name` or `item`, and its nodes no `ref` or `twist`: the
  caller holds that definition.

- `nodes`: each node where it is now (`point`), the surface's outward
  normal there for a node on a face (`normal`), its length along the
  route (`along`), its `support` (`free`, `face`, `edge`, `point` or
  `port`), its reference as stored (`ref`), whether what it was attached
  to is gone (`lost`) and its `twist`. The in-view handles are drawn at
  `point`.

- `polyline`: the route's centre line as points, close enough to draw;
  `frames` (only when asked for) the samples behind it: the unit
  `tangent` and the section's `y` direction (`normal`) at each.

- `runs`: the stretches that lie on a face, for agents.

- `bend_radius`, `bend_radius_edge`: the radii the route was held to
  (the item's own or its type's); `slack`: with a `fixed_length`, that
  length less the routed one (negative: too short).

- `smallest_bend`: the route's tightest bend, to show beside the radius
  it may not go below (`bend_radius`): the `radius` of the circle through
  three neighbouring samples that is the smallest, where it is (`along`,
  `point`); `null` for a straight route. Of a section that is not round
  its bends over the flat side alone (about the section's `x`: the
  circle's radius over its share along the sample's `normal`), and
  `smallest_bend_edge` its bends over the edge (about `y`), beside
  `bend_radius_edge` (`null` for a round section or a route that does not
  bend that way). Estimates as close as the samples are; whether the
  route is too tight is the `bend_too_tight` and `edge_bend_too_tight`
  problems' to say.

### Flex > End ports

`ref` is what a node's `port` stores. `position` is the middle of the
cap (of its outer boundary, so also of a hollow one), `direction` the
cap's outward normal: an item that begins there leaves along it. `x_axis`
is the section's orientation: the direction of the cap's width, square
to `direction` (for a round cap any such direction, the same on every
evaluation), and `size` the cap's extent along `x_axis` and across it.
`kind` is `pipe` or `flex`. A cap that a later feature removed (a pipe
joined end to end with another body) is not listed.

## Hanging cables

| Command | Fields | Result |
|---|---|---|
| `flex.hang` | `flex` (the item's uid), `pins` (optional: the ids of the nodes that stay where they are; when left out, both ends and every node attached to a face, an edge, a point or a port: *Pins* above), `damping` (optional: 0 to 1, 0.5 when left out; *Damping* above) | the hanging item (below); refused without a direction of gravity (`set the direction of gravity first`), for a feature that is not a Flex item, or an item without a route |
| `flex.hang_step` | `seconds` (default 1/30, at most 10), `grab` (optional: `{"point": [x, y, z], "target": [x, y, z]}`, the point of the chain where the pointer took it and where the pointer is now) | the hanging item after the step. With `grab`, the chain's point nearest to `point` at the first step that has one is pulled to `target` (no faster than half the resting distance per substep, and not into a body) at this step and every step after that has a `grab`, whatever its `point`; a step without one lets it go. A pinned point that is dragged stays pinned where it is left |
| `flex.hang_set` | `pins` (the ids of the nodes pinned; the others let go), `length` (the item's length, mm), `damping` (0 to 1), one or more of them | the hanging item: a new length spreads the chain evenly along where it is now, its pinned points where they are; a new damping holds it back from the next step on. Refused with none of them (`flex.hang_set takes pins, a length, a damping or more of them`) and for a damping outside 0 to 1 (`the damping must be from 0 to 1, got 1.5`) |
| `flex.hang_lock` | | as the `flex.*` commands (`flex`, `nodes`, `length`, `warnings`) and `deviation` (mm: the farthest the chain is from the route through the nodes); one undo step `Edit Flex1`. Refused (the item still hangs) when the kept nodes are not a valid item or the item is not made whole along them (*Lock* below) |
| `flex.hang_cancel` | | `cancelled`: whether an item hung; the design is not changed |

The hanging item, points in the item's component's coordinates (as the
`flex` query's):

```json
{"flex": "F7", "length": 300, "segment": 10, "at_rest": false, "time": 0.033,
 "taut": false, "grabbed": 150.0, "damping": 0.5,
 "polyline": [[0, 0, 40], …],
 "normals": [[0, 0, 1], …],
 "touching": [false, false, true, …],
 "nodes": [{"id": "n1", "index": 0, "point": [0, 0, 40], "along": 0, "pinned": true,
            "support": "port", "moved": false}, …]}
```

- `polyline`, `normals`: the chain's points and the section's `y` at
  each (its direction and its length along the chain follow from the
  points: nothing is given twice, a step answers many times a second);
  `touching`: whether each point lies on a body.

- `nodes`: the item's nodes as points of the chain (`index`), where they
  are now, whether each is pinned, what it was attached to before
  (`support`, as the `flex` query's) and whether it was dragged while
  pinned (`moved`).

- `grabbed`: the length along the chain of the point the pointer holds,
  null when none; `time`: the seconds the step simulated (whole substeps); `taut`: the
  chain is pulled longer than its length between its pins (more than 1 %);
  `damping`: the session's (*Damping* above).
