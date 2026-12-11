{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_body_visible",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_body_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_body_visible.json)

Commands \> Visibility and display

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_body_visible.json)

## Native command JSON Schema

Shows or hides a body, or makes its visibility follow a condition; one of visible and expression. Its reference: model\_reference \{"command": "set\_body\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_visible" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` expression ` | ` string ` | No | Instead of visible: a condition the visibility follows (Lid = 'Yes'); "" removes it |  |
| ` visible ` | ` boolean ` | No | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_body_visible",
    "uid": "F2.b0",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides a body, or makes its visibility follow a condition; one of visible and expression. Its reference: model_reference {\"command\": \"set_body_visible\"}.",
  "examples": [
    {
      "cmd": "set_body_visible",
      "uid": "F2.b0",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_body_visible"
    },
    "expression": {
      "description": "Instead of visible: a condition the visibility follows (Lid = 'Yes'); \"\" removes it",
      "type": "string"
    },
    "uid": {
      "description": "The body (its uid, F2.b0)",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_visible",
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
| `set_body_visible` | `uid`, `visible`, or `expression` (a condition; [Bindings](commands-2.md#bindings-values-from-expressions)) | |

Bindings: values from expressions

| Command | `expression` | Undo step |
|---|---|---|
| `set_body_visible` | a condition: shown while it holds | `Show Body1 When` |

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step (GitHub
mitcad/Mitcad#1299), so that the view shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`,
mitcad#800), keeps it. Only `bodies` are hidden: the `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

## The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches`
  its sketches (planar and 3D), `construction` its construction planes,
  axes, points and Intersection Curves. The component's folder is one for
  all its occurrences. No item's own light bulb (`set_feature_visible`,
  `set_body_visible`) and no body's Show When condition changes, and
  they can still be changed while the folder is hidden: showing the
  folder again shows what they show.
