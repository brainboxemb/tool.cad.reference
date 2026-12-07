{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "set_component_color",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/set_component_color.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/set_component_color.json)

A component's chosen color

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/set_component_color.json)

## Native command JSON Schema

Gives a component (not the root) one of the application's eight component palette colors, which its Browser rows, timeline band, Component Colors and section caps take, or the automatic color again. Result: component, color. Its reference: model\_reference \{"command": "set\_component\_color"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_component_color" ` | Yes |  |  |
| ` component ` | ` string ` | Yes | The component: its uid (C2; C0 the root) or name |  |
| ` color ` | ` integer \| null ` | No | The palette's color, 0 to 7; null or left out: the automatic one | minimum: ` 0 `; maximum: ` 7 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_component_color",
    "color": 3,
    "component": "C2"
  },
  {
    "cmd": "set_component_color",
    "color": null,
    "component": "C2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a component (not the root) one of the application's eight component palette colors, which its Browser rows, timeline band, Component Colors and section caps take, or the automatic color again. Result: component, color. Its reference: model_reference {\"command\": \"set_component_color\"}.",
  "examples": [
    {
      "cmd": "set_component_color",
      "color": 3,
      "component": "C2"
    },
    {
      "cmd": "set_component_color",
      "color": null,
      "component": "C2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_component_color"
    },
    "color": {
      "description": "The palette's color, 0 to 7; null or left out: the automatic one",
      "maximum": 7,
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "component": {
      "description": "The component: its uid (C2; C0 the root) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "component"
  ],
  "title": "set_component_color",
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

## A component's chosen color

The application gives every component other than the root a color of its
component palette (eight colors; which palette is a preference of the
application, not of the design): automatically by the component's place
among the components, or the one chosen for it in the Browser's Color ▸
menu. The chosen one is stored with the component as a slot of the
palette, 0 to 7, so that it follows the palette the user has chosen.

`{"cmd": "set_component_color", "component": "C2", "color": 3}` chooses
it; `"color": null` (or left out) gives the component its automatic color
again. `component` is a uid or a name. One undo step (`Color of
Bracket`, `Reset Color of Bracket`); the same color again changes
nothing. Refused: the root (`the root component keeps its own color`)
and a color outside the palette (`a component's color is one of the
palette's 8, 0 to 7`). Result: `component`, `color`.

The `components` query lists the chosen color as `color` (left out while
the component has its automatic one). The design file keeps it with the
component (`"color": 3`; a design file with one outside 0 to 7 does not
open); a rename keeps it, and a copy of the component takes it along.
`update_link` (Update Link, Update All Links) keeps the chosen colors of
the linked component and of the components made for the design's
components it keeps (mitcad#3170); a component it removes goes with its
color, and Undo of the update gives it back. A
design exported as a script sets it with `set_component_color` after the
components' policies. The application gives a variants' family (one
component to the user) its first component's color, and its Color ▸ sets
it there.

Code: `ComponentDef::color` (`core/model/src/assembly.rs`),
`Document::set_component_color` (`core/model/src/document/components.rs`),
`core/model/src/file/v2.rs`, `core/model-api/src/components.rs`. Tests:
`core/model-tests/assembly/src/component_color_tests.rs`,
`core/model-tests/links/src/link_color_tests.rs`.
