{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "gravity",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/gravity.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/gravity.json)

Gravity \> Commands

## Native reference text

Gravity > Commands

| Query | Fields | Result |
|---|---|---|
| `gravity` | | `direction` (null without one), `source`, `source_direction` (what the source gives at the marker now), `hanging` (the uid of the Flex item that hangs, null when none does) |

### Gravity > The direction of gravity

Stored in the design file (`gravity`, left out without one) and undone
as any change: a unit vector in the design's coordinates and what it was
taken from.

- Recompute reads the vector only: what it was taken from may change
  later without the design changing; the `gravity` query says what that
  gives now (`source_direction`), and `gravity.set` with it again takes
  it.

### Gravity > Commands

| Command | Fields | Result |
|---|---|---|
| `gravity.set` | `direction` [x, y, z] (any length), or `geometry` (a [reference](commands.md#references-to-geometry)) with `occurrence` (optional, the path it was picked at) and `reverse` (default false) | the `gravity` query's answer; undo step `Set Gravity` |
| `gravity.clear` | | the same; undo step `Clear Gravity` |
