{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "explode_views",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/explode_views.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/explode_views.json)

Exploded views

## Native reference text

Exploded views

| Query | Fields | Result |
|---|---|---|
| `explode_views` | | every view in the order added: `name`, `component`, `component_name`, `seconds` (the animation's length), `steps`: each with `index`, `name` (shown), `own_name`, `occurrences` (`path`, `name`), `bodies` (`body`, `name`), `distance`, `direction`, `angle`, `axis` (as kept, a geometry's `occurrence_name` too, and `resolved`: the unit direction it gives now in the component's coordinates, `flip` applied, left out when it cannot be found; mitcad#2328), `trails`, `point`, `seconds` |

## Exploded views

A step, in commands, in the `explode_views` query and in the design file:

| Field | Meaning |
|---|---|
| `name` | its own name; left out, `Step <n>` |
| `occurrences` | the occurrences it moves, paths from the view's component (in commands by uids `O1/O4` or names `Arm:1/Pin:1`); what they place moves with them |
| `bodies` | bodies of the view's component itself it moves (in commands by uid or name) |
| `distance`, `direction` | how far it moves them, along what: a number (mm) or an expression (`40 mm`, `gap * 2`) read with the design's parameters |
| `angle`, `axis` | how far it turns them, about what: a number (degrees) or an expression (`90 deg`) |
| `trails` | trail lines (default on): from each moved part's reference point where the step found it to where it leaves it |
| `point` | the trails' reference point in the component's coordinates where the design has it assembled; left out, each part's bounding box centre |
| `seconds` | its time in the animation (default 1) |

**The design file** keeps the views in `explode_views` (`name`,
`component` unless the root, `steps` as above, with uids), left out when
there are none. A view of a component the file does not have, or a step
of an occurrence not where its path says, is refused.
