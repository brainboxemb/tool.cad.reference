{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "movement_level",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/movement_level.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/movement_level.json)

Movement levels of components

## Native reference text

Movement levels of components

| Query | Fields | Result |
|---|---|---|
| `movement_level` | none | `level` (the window's: `play`, `joints` or `full`; `full` in a new document), `movement` (the root's policy setting), `highest` (the highest level that setting allows) |

## Movement levels of components

**The window's level.** The application gives it with an Internal
command, which an external client cannot send; the query reads it:

```json
{"cmd": "set_movement_level", "level": "joints"}
{"query": "movement_level"}
→ {"level": "joints", "movement": "free", "highest": "full"}
```

The application keeps the level at or below `highest` and a read-only
window at `play`; the model checks only what it is given.
