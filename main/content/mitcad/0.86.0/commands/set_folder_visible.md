{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_folder_visible",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_folder_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_folder_visible.json)

The eyes of a component's folders

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_folder_visible.json)

## Native command JSON Schema

The eye of a component's Bodies, Sketches or Construction folder, of its origin and joint origins (origins), or of the root's Annotations folder: a hidden folder hides all it holds. Its reference: model\_reference \{"command": "set\_folder\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_folder_visible" ` | Yes |  |  |
| ` folder ` | ` string ` | Yes | The folder | enum: ` ["bodies", "sketches", "construction", "annotations", "origins"] ` |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |
| ` component ` | ` string ` | No | The component by uid or name; the root's when left out (the only one with annotations) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_folder_visible",
    "folder": "sketches",
    "visible": false
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The eye of a component's Bodies, Sketches or Construction folder, of its origin and joint origins (origins), or of the root's Annotations folder: a hidden folder hides all it holds. Its reference: model_reference {\"command\": \"set_folder_visible\"}.",
  "examples": [
    {
      "cmd": "set_folder_visible",
      "folder": "sketches",
      "visible": false
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_folder_visible"
    },
    "component": {
      "description": "The component by uid or name; the root's when left out (the only one with annotations)",
      "type": "string"
    },
    "folder": {
      "description": "The folder",
      "enum": [
        "bodies",
        "sketches",
        "construction",
        "annotations",
        "origins"
      ],
      "type": "string"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "folder",
    "visible"
  ],
  "title": "set_folder_visible",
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

The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins` (the component's origin and joint origins, mitcad#3997), or the root's `annotations`, mitcad#2041), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins` unless nothing changes; nothing recomputed; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

## Systems on mount frames and grid boards edge to edge

**Origins of inserted components.** A component's origin and joint
origins can be hidden for it alone: the display's folder `origins`
(`set_folder_visible` with `"folder": "origins"`, labelled `Show Origins`
/ `Hide Origins`, an undo step that recomputes nothing; the `document`
query's `display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown, as before; `false` hides a file's
too, `true` shows a library component's. The setting is part of the
insert's own undo step and applies to the components the insert makes
(not to another occurrence of one the design had). Hidden, they are not
drawn or picked in the view; placing by them, Joint and the queries work
as before. A design without the setting shows every component's origins.
`mount_preview` takes `show_origins` and does not use it.
