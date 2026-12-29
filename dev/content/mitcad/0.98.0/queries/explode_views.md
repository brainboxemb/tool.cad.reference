{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "explode_views",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/explode_views.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/explode_views.json)

Exploded views \> Explode view commands and queries

## Native reference text

Exploded views > Explode view commands and queries

| Query | Fields | Result |
|---|---|---|
| `explode_views` | | every view in the order added: `name`, `component`, `component_name`, `seconds` (the animation's length), `steps`: each with `index`, `id`, `instruction` (its number in [assembly instructions](drawing-views.md#assembly-instructions): 1 is the last step), `name` (shown), `own_name`, `note`, `occurrences` (`path`, `name`), `bodies` (`body`, `name`), `placed_bodies` when there are any (`body`, `occurrence`, `name`, `occurrence_name`), `distance`, `direction`, `angle`, `axis` (as kept, a geometry's `occurrence_name` too, and `resolved`: the unit direction it gives at the query in the component's coordinates, `flip` applied, left out when it cannot be found), `trails`, `point`, `seconds` |

### Exploded views > Explode view steps

A step, in commands, in the `explode_views` query and in the design file:

| Field | Meaning |
|---|---|
| `name` | its own name; left out, `Step <n>` |
| `note` | what to do or watch when its parts are put in place, at most 2000 characters: shown on the step's page of [assembly instructions](drawing-views.md#assembly-instructions); an empty one takes it away |
| `id` | which step it is, through every change of its name, place and motion: given by the document, never to another step of the view. In a command only in `edit_explode_view`'s `steps`: a step without one that moves the same as a step before is that step; one of no step of the view is refused |
| `occurrences` | the occurrences it moves, paths from the view's component (in commands by uids `O1/O4` or names `Arm:1/Pin:1`); what they place moves with them |
| `bodies` | bodies of the view's component itself it moves (in commands by uid or name) |
| `placed_bodies` | single bodies of components placed below the view's, moved without the rest of what their occurrence places: each `body` and `occurrence`, the path from the view's component that places it (in commands both by uid or name); what a step has when bodies it moved went into a component with others in it, or only some of the bodies that went were its, or a component took its parts in ([below](#explode-views-and-edits-of-the-design)) |
| `distance`, `direction` | how far it moves them, along what: a number (mm) or an expression (`40 mm`, `gap * 2`) read with the design's parameters |
| `angle`, `axis` | how far it turns them, about what: a number (degrees) or an expression (`90 deg`) |
| `trails` | trail lines (default on): from each moved part's reference point where the step found it to where it leaves it |
| `point` | the trails' reference point in the component's coordinates where the design has it assembled; left out, each part's bounding box centre |
| `seconds` | its time in the animation (default 1; more than 0) |

- **A direction or an axis** is `[x, y, z]` or an axis name (`"x"`,
  `"-y"`, `"z"`) of the view's component, or an object: `{"vector": [x,
  y, z]}`, or `{"occurrence": <path from the view's component>,
  "geometry": <reference>}` (an edge, an axis, a face, a plane, an origin
  axis of the component or of an occurrence's component, as a joint
  origin's geometry), each with `"flip": true` for the other way.

- **`toward`:** in commands a geometry direction or axis may also give
  `"toward": [x, y, z]` (the Explode Step panel's arrow, in the
  component's coordinates): `flip` is set so that the geometry's
  direction points along it (`toward` itself is not kept; with a vector
  it is refused).

- **Geometry follows the design:** it is resolved again whenever the
  explode is worked out, so the step follows edits of the design (an
  edited edge, a face turned with its occurrence); a vector stays as it
  is. The geometry's frame gives it as a joint origin's does: a planar
  face's outward normal, a round face's or a circular edge's axis, a
  straight edge, an axis, a plane's normal; an axis turns about the line
  through the frame's origin. An axis given as a vector alone turns about
  the centre of the parts the step moves, where the earlier steps left
  them.

- **Move and turn:** a step moves along its direction, turns about its
  axis, or both (the turn first, then the move); one with neither is
  refused.

- **Steps add up.** Each step is applied after the earlier ones: a part
  moved in two steps ends at the sum of both, an occurrence moved with
  its parent moves with it, and a turn is about the axis where the design
  has it assembled (a vector's centre where the earlier steps left the
  parts).

### Exploded views > Exploded views in the design file and the application

- **The design file** keeps the views in `explode_views` (`name`,
  `component` unless the root, `steps` as above, with uids), left out
  when there are none. A view of a component the file does not have, or
  a step that moves an occurrence not where its path says, is refused. The
  occurrence a direction or an axis is taken from may be gone: the design
  opens, and the step says that its geometry is gone.

## One step of an explode view

A base view with an explode view shows every step done. `explode_step` of
`add_drawing_view` and `edit_drawing_view` shows one of its steps alone, as
the design is put together:

- **The step is kept, not its number.** The view keeps the step's identity
  (`explode_step_id` in the `drawing` query, `id` in `explode_views`): a
  step added, moved or removed elsewhere changes the view's number, not
  what it shows. Once its step is removed, the view shows the design
  assembled and says so in its `warnings`.
