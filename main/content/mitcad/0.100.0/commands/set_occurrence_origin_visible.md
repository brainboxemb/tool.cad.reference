{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_occurrence_origin_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_occurrence_origin_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_occurrence_origin_visible.json)

An occurrence's origin drawn by its eye

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_occurrence_origin_visible.json)

## Native command JSON Schema

The eye of an occurrence's Origin folder (mitcad#6001): the application draws that component's origin pale where the occurrence places it, whatever component is active, while View \> Show \> Origins, the root's Origin folder, the component's origins (set\_folder\_visible, folder origins), the occurrence's light bulb and Isolate show it; not picked in the view. Off by default; display state the design keeps, one undo step that recomputes nothing unless nothing changes. The document query lists the eyes that are on in display.occurrence\_origins. Its reference: model\_reference \{"command": "set\_occurrence\_origin\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_occurrence_origin_visible" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its path from the root by uids or names (O1/O4, Arm:1/Pin:2), or its uid or name while it is placed in one place only; not the root |  |
| ` visible ` | ` boolean ` | Yes | The component's origin drawn there or not |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_occurrence_origin_visible",
    "occurrence": "O1",
    "visible": true
  },
  {
    "cmd": "set_occurrence_origin_visible",
    "occurrence": "Arm:1/Pin:2",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The eye of an occurrence's Origin folder (mitcad#6001): the application draws that component's origin pale where the occurrence places it, whatever component is active, while View > Show > Origins, the root's Origin folder, the component's origins (set_folder_visible, folder origins), the occurrence's light bulb and Isolate show it; not picked in the view. Off by default; display state the design keeps, one undo step that recomputes nothing unless nothing changes. The document query lists the eyes that are on in display.occurrence_origins. Its reference: model_reference {\"command\": \"set_occurrence_origin_visible\"}.",
  "examples": [
    {
      "cmd": "set_occurrence_origin_visible",
      "occurrence": "O1",
      "visible": true
    },
    {
      "cmd": "set_occurrence_origin_visible",
      "occurrence": "Arm:1/Pin:2",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_occurrence_origin_visible"
    },
    "occurrence": {
      "description": "The occurrence: its path from the root by uids or names (O1/O4, Arm:1/Pin:2), or its uid or name while it is placed in one place only; not the root",
      "type": "string"
    },
    "visible": {
      "description": "The component's origin drawn there or not",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "visible"
  ],
  "title": "set_occurrence_origin_visible",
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

An occurrence's origin drawn by its eye

| Command | Fields | Result |
|---|---|---|
| `set_occurrence_origin_visible` | `occurrence` (its path from the root by uids or names, `O1/O4` or `Arm:1/Pin:2`, or its uid or name while it is placed in one place only), `visible` (true or false) | `{}`; one undo step `Show Origin of A:1` (`Hide Origin of A:1`; a path's names joined by `/`), none when it is so already |

## An occurrence's origin drawn by its eye

```json
{"cmd": "set_occurrence_origin_visible", "occurrence": "O1", "visible": true}
{"cmd": "set_occurrence_origin_visible", "occurrence": "Arm:1/Pin:2", "visible": false}
```

Code: `core/model/src/document/occurrence_origins.rs`
(`set_occurrence_origin_visible`, `occurrence_origins_shown`),
`core/model/src/document/display.rs` (`DisplayState::occurrence_origins`),
`core/model-api/src/occurrence_origins.rs`; the application's
`app/browser/ComponentOrigin.cpp` (`drawnByEye`). Tests:
`core/model-tests/api/src/occurrence_origin_eye_6001_tests.rs`,
`app/tests/component_origin.cpp`, the UI test ui-component-origin
(tools).

### Visibility and display > The eyes of a component's folders

- `origins`: the origins of a component from a library, also one that a
  linked design has from a library, are hidden without an entry; shown,
  they are kept as `"origins": false`, and any other component's hidden
  as `"origins": true` ([Origins of inserted
  components](linked-designs.md#origins-of-inserted-components)).
  Hidden, the component's origin and joint origins are not
  drawn or picked in the view; placing by them, Joint and the queries
  work with them as with shown ones. `insert_component`'s `show_origins`
  sets it for the components an insert makes, in the insert's own undo
  step (a library component's hidden, a design file's shown when left
  out;
  [Systems on mount frames and grid boards edge to edge](linked-designs.md#systems)).
  A library component's, and those of the components inside it, are hidden
  until they are shown here or by `show_origins`, also in a design that has
  no display state of its own. Shown, they are kept in the file as
  `display.folders.<component>.origins_shown`.
  Hidden, it also hides the origin an occurrence's Origin folder's eye
  draws (`set_occurrence_origin_visible`,
  [An occurrence's origin drawn by its eye](assemblies.md#an-occurrences-origin-drawn-by-its-eye)).
