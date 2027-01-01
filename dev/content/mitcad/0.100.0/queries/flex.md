{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/flex.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/flex.json)

Flex items \> Flex commands and queries

## Upstream example (not replay-verified)

```json
{
  "frames": true,
  "query": "flex",
  "uid": "F7"
}
```

## Native reference text

Flex items > Flex commands and queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid` (needed unless `preview`); `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`; refused when no flex item is being previewed); `frames` (default false) | [The flex query's answer](#the-flex-querys-answer) |

## Flex items

A Flex item is a flexible item laid through the model: a wire, a cable,
a hose, a flat cable, a strip, a belt. It is a feature type of its own,
`flex`, with its own commands (`flex.*`) and queries (`flex`,
`flex_items`, `end_ports`, `flex_types`). What is stored is the item (its
type's data), the nodes and the options; the **route** between the nodes
is derived on every evaluation: the shortest one that passes through no
body and stays within the item's bend radius, along the surfaces the
nodes lie on. A route with problems still makes the solid, with warnings
whose places show where. Code: `core/model-base/src/flex.rs` (the stored
type and the kernel's inputs and results),
`core/model/src/features/flex.rs` (the feature),
`core/model/src/document/flex.rs` (its results and edits),
`core/model-api/src/flex.rs` (commands and queries),
`core/model/src/flex_library.rs` (the library of types),
`geometry/include/mitcad/geometry/flex.hpp` (routing, the solid, end
ports).

### Flex items > The Flex feature: flex

- `fixed_length`: a value (slot `fixed_length`): the item is that long.
  Longer than the route (by more than 0.01 mm), with a [direction of
  gravity](#gravity) in the design, its slack hangs that way ([Hanging
  slack](#hanging-slack)); without one the route is not changed and the
  `flex` query reports `slack`, the fixed length less the routed one.
  Shorter than the route (by more than 0.01 mm), the item warns
  `too_short`.

- `length`: the item's own reference parameter (slot `length`), which
  every evaluation sets to the route's length: a driven parameter
  (`kind` `reference`, comment `Flex1 length (driven)`) that expressions
  and later features use, and that nothing sets. Left out of a
  definition, the item keeps the one it has or gets a new one with the
  next free name; the `flex` query names it (`length_parameter`). A
  parameter that is not the item's own is refused.

### Flex items > Flex warnings, not failures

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

### Flex items > Flex commands and queries

The item is made with `add_feature` and a `flex` definition, and may be
changed whole with `edit_feature`; both have their preview
([Preview](core.md#preview)), which the `flex` query reads with
`"preview": true` for the route under the pointer. For pointer moves and
node drags the previewed definition carries `"route_only": true`: the
nodes are placed and the route is worked out (by the same router, with
what it keeps between calls), and no solid is built, so the preview has
no body and costs the route alone. That route is a quicker, rougher
one: its points at the coarser steps only, with fewer of the passes that
bend it within its limits (the item, and its preview without
`route_only`, take the full route). The `flex` query's `preview` then
gives the nodes, the polyline, the frames, the length and the problems
with their places. `route_only` in a command that is not a preview is
refused (`route_only is for a previewed flex item: preview the command,
or leave it out`).

The `flex.*` node and item commands change one thing each, as one undo
step (`Edit Flex1`), and answer with the item as the change leaves it:
`flex` (its uid), `node` (the node made or changed: given by
`flex.add_node`, `flex.move_node`, `flex.attach_node` and
`flex.set_twist`), `nodes` (the ids in order), `length` and `warnings`.

| Command | Fields | Result |
|---|---|---|
| `flex.add_node` | `flex` (the feature's uid), `at` [x, y, z], `on` or `port` (optional, as a node's; with `occurrence` and `context` for geometry of another component), `twist` (optional, default 0), `place`: `"end"` (default: after the last node, the item grows), `"start"` (before the first) or `{"after": "n2"}` (between that node and the next) | `node` the new id |
| `flex.move_node` | `flex`, `node`, `at` [x, y, z] | the node put there: a free node at the point, an attached one at the point of its face, edge or point nearest to it (its attachment stays) |
| `flex.attach_node` | `flex`, `node`, exactly one of `on` (a reference), `port` (a cap face) or `"free": true` (with `occurrence` and `context` for geometry of another component); `at` (optional: where on the new face or edge; left out, where the node is at present) | the node attached to that instead, or free in space where it is; refused with none or more than one of `on`, `port` and `free` (`flex.attach_node takes one of on, port and free`) |
| `flex.delete_node` | `flex`, `node` | the route goes straight from the node before to the node after; refused when two nodes would not be left (`the item needs at least two nodes; delete the item instead`); no `node` in the answer |
| `flex.set_twist` | `flex`, `node`, `twist` (radians, a finite number) | |
| `flex.set_item` | `flex`, and what changes: `item` (the whole item, as in the definition) or `type` (the id of a [Flex type](#flex-types), copied into the item with its `origin`: a built-in one, or with `library` (`user`, `project`; `project` then the project's folder) one of that library; not both, `flex.set_item takes the item or a type's id, not both`), `profile` (`null`: the item's own section again), `bend_radius`, `bend_radius_edge`, `fixed_length` (values; `null` takes one away, left out leaves it) | no `node` in the answer. MCP refuses the `library` form (it reads a library's folder): a built-in type by its id, or the item written whole |

#### Flex items > Flex commands and queries > Flex items through the design's changes

A node on another component's geometry follows when its occurrence
moves, and its links follow when features or components are moved,
copied (Paste New), reparented or saved as a design of their own (nodes
on geometry left outside become free nodes where they are). Reorient
Design turns the nodes' places. An item before the timeline marker's
position that is rolled back keeps its definition; the `flex` query then
gives `status` `rolled_back` without a route.

### Flex items > End ports

`ref` is what a node's `port` stores. `position` is the middle of the
cap (of its outer boundary, so also of a hollow one), `direction` the
cap's outward normal: an item that begins there leaves along it.
`x_axis` is the section's orientation: the direction of the cap's width,
square to `direction` (for a round cap any such direction, the same on
every evaluation), and `size` the cap's extent along `x_axis` and across
it. `kind` is `pipe` or `flex`. A cap that a later feature removed (a
pipe joined end to end with another body) is not listed.

### Hanging cables > Hanging cable commands and query

| Command | Fields | Result |
|---|---|---|
| `flex.hang` | `flex` (the item's uid), `pins` (optional: the ids of the nodes that stay where they are; when left out, both ends and every node attached to a face, an edge, a point or a port: *Pins* in [How a hanging cable moves](#how-a-hanging-cable-moves)), `damping` (optional: 0 to 1, 0.5 when left out; *Damping* there) | the hanging item (below); an item that hung before is put back first. Refused without a direction of gravity (`set the direction of gravity first`), for a feature that is not a Flex item, an item not made (`the item has not been made; it can hang once it has a route`) or without a route (`the item has no route to hang from`), a section with no thickness, a pin that is no node of the item (`the item has no node n9`) and a damping outside 0 to 1 |
| `flex.hang_step` | `seconds` (default 1/30, more than 0 and at most 10), `grab` (optional: `{"point": [x, y, z], "target": [x, y, z]}`, the point of the chain where the pointer took it and where the pointer is, finite numbers) | the hanging item after the step. With `grab`, the chain's point nearest to `point` at the first step that has one is pulled to `target` (no faster than half the resting distance per substep, and not into a body) at this step and every step after that has a `grab`, whatever its `point`; a step without one lets it go. A pinned point that is dragged stays pinned where it is left |
| `flex.hang_set` | `restart` (true: let hang again from its route), `pins` (the ids of the nodes pinned; the others let go), `length` (the item's length, mm, greater than zero), `damping` (0 to 1), one or more of them | the hanging item: `restart` puts the chain back along the route it was let hang from, still, each node where it was there, before the others given; its pins, length and damping stay (the panel's Drop Again); a new length spreads the chain evenly along where it is, its pinned points where they are; a new damping holds it back from the next step on. Refused with none of them (`flex.hang_set takes a restart, pins, a length, a damping or more of them`), for a damping outside 0 to 1 (`the damping must be from 0 to 1, got 1.5`) and for a length not greater than zero |
| `flex.hang_lock` | | as the `flex.*` commands (`flex`, `nodes`, `length`, `warnings`) and `deviation` (mm: the farthest the chain is from the route through the nodes); one undo step `Edit Flex1`. Refused (the item still hangs) when the kept nodes are not a valid item or the item is not made whole along them ([Locking a hanging cable](#locking-a-hanging-cable)) |
| `flex.hang_cancel` | | `cancelled`: whether an item hung; the item is put back as it was and the design is not changed |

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
  are, whether each is pinned, what it was attached to before
  (`support`, as the `flex` query's) and whether it was dragged while
  pinned (`moved`).

- `grabbed`: the length along the chain of the point the pointer holds,
  null when none; `time`: the seconds the step simulated (whole
  substeps); `taut`: the chain is pulled longer than its length between
  its pins (more than 1 %); `damping`: the session's (*Damping* in [How
  a hanging cable moves](#how-a-hanging-cable-moves)).
