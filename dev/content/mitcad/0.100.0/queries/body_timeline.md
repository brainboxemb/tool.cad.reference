{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "body_timeline",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/body_timeline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/body_timeline.json)

Queries \> body\_timeline

## Native reference text

Queries > body_timeline

| Query | Fields | Result |
|---|---|---|
| `body_timeline` | `body` | `body`, `name`, `features` (feature uids in timeline order), `component` (the component the body is in after the last of them) |

### Commands > clone_body

- [`body_timeline`](#body_timeline) lists the steps that make and change
  the source and the clone.

### Queries > body_timeline

```json
{"query": "body_timeline", "body": "F4.b0"}
```

It lists, over the whole timeline (also after the marker): the step that
made the body; every later step that may change it, classified by
definition as a recompute's final bodies classify them (the bodies a step
names, any body of its component, any body at all), following the body
into the component a `component_from_bodies` on it makes; and, step by step
backwards, what each of those uses (its referenced features: a sketch,
construction geometry, the creator of a body it reads with that body's own
steps before it), in any component. After [`clone_body`](#clone_body) the
source's list holds the copy step (it names the source); the clone's holds
the source's steps through the copy, the copy and the component step. A
body that no step made is refused. The application's timeline filter on a
body (Show in Timeline Only on a body's row) shows these steps and the
joints that place the body's component.
