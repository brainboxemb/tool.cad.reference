{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_isolation",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_isolation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_isolation.json)

Commands \> Visibility and display

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_isolation.json)

## Native command JSON Schema

Isolates the view to bodies and occurrences; none (an empty list) shows everything again. Its reference: model\_reference \{"command": "set\_isolation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_isolation" ` | Yes |  |  |
| ` items ` | ` array ` of (` object `) | No | What stays shown | default: ` [] ` |


### Structure: ` items `

- ` Array item ` — ` object `
    - ` body ` — ` string `: A body (its uid, F2.b0); pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" `
    - ` occurrence ` — ` string `: The occurrence that places the body ("" for the root's), or without body an occurrence by its path from the root (O1/O4)

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_isolation",
    "items": [
      {
        "body": "F2.b0"
      },
      {
        "occurrence": "O1"
      }
    ]
  },
  {
    "cmd": "set_isolation",
    "items": []
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Isolates the view to bodies and occurrences; none (an empty list) shows everything again. Its reference: model_reference {\"command\": \"set_isolation\"}.",
  "examples": [
    {
      "cmd": "set_isolation",
      "items": [
        {
          "body": "F2.b0"
        },
        {
          "occurrence": "O1"
        }
      ]
    },
    {
      "cmd": "set_isolation",
      "items": []
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_isolation"
    },
    "items": {
      "default": [],
      "description": "What stays shown",
      "items": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "A body (its uid, F2.b0)",
            "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrence that places the body (\"\" for the root's), or without body an occurrence by its path from the root (O1/O4)",
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_isolation",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_isolation` | `items`: `{"body": "F3.b0", "occurrence": "O1"}` (a body, in the occurrence that places it, none for the root's) or `{"occurrence": "O1/O4"}` (an occurrence by its path); none: unisolate | undo step `Isolate 2 item(s)` / `Unisolate`; an occurrence that is not there is refused |

### Body geometry in a sketch's plane > Out of the plane

The visible bodies are those the view shows: a body hidden by its light
bulb or by one of an occurrence above it is left out, and so is one that
Isolate (`set_isolation`) leaves out of the view (mitcad#1702, GitHub
#254: the Dimension tool hovered and picked edges of components Isolate
hid), the sketch's own component's included when the isolation leaves
it out. Isolate and Unisolate change the bodies looked at, so the
[key](#the-key-of-a-sketchs-body-geometry-mitcad1646) too.

## New content under hidden parents is shown

**New content joins an active isolation** (mitcad#4050, Cloud #1527: a
part from Component from Web stayed out of the view after Move/Copy's
OK, because six other components were isolated). An isolation
(`set_isolation`, the document's `display.isolated`) hides the same way:
the same commands add what they made to it when it would leave it out.
