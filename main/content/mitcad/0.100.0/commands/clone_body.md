{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "clone_body",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/clone_body.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/clone_body.json)

Commands \> clone\_body

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/clone_body.json)

## Native command JSON Schema

Clone Body: a copy of a body at the timeline marker that becomes the only body of a new component inside the body's component, where the body is, with its own occurrence. Changes before that step change both bodies; later features change the one they work on. One undo step. Result: feature (the copy step), body, body\_name, component\_feature, component, name, occurrence. Its reference: model\_reference \{"command": "clone\_body"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body to clone, by uid (F3.b0); it must exist at the timeline marker |  |
| ` cmd ` | ` "clone_body" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "body": "F3.b0",
    "cmd": "clone_body"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Clone Body: a copy of a body at the timeline marker that becomes the only body of a new component inside the body's component, where the body is, with its own occurrence. Changes before that step change both bodies; later features change the one they work on. One undo step. Result: feature (the copy step), body, body_name, component_feature, component, name, occurrence. Its reference: model_reference {\"command\": \"clone_body\"}.",
  "examples": [
    {
      "body": "F3.b0",
      "cmd": "clone_body"
    }
  ],
  "properties": {
    "body": {
      "description": "The body to clone, by uid (F3.b0); it must exist at the timeline marker",
      "type": "string"
    },
    "cmd": {
      "const": "clone_body"
    }
  },
  "required": [
    "cmd",
    "body"
  ],
  "title": "clone_body",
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

Commands > clone_body

| Command | Fields | Result |
|---|---|---|
| `clone_body` | `body` (it must exist at the timeline marker, in a component that can be changed) | `feature` (the copy step, a `move` with `copy` and the identity), `body` (the clone, `<feature>.b0`), `body_name`, `component_feature` (the `component_from_bodies` step), `component`, `name`, `occurrence`; undo step `Clone Body1` |

### Commands > clone_body

```json
{"cmd": "clone_body", "body": "F2.b0"}
```

### Queries > body_timeline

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
