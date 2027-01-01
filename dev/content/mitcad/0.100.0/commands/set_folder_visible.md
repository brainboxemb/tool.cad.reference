{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_folder_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_folder_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_folder_visible.json)

Visibility and display \> The eyes of a component's folders

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_folder_visible.json)

## Native command JSON Schema

The eye of a component's Bodies, Sketches or Construction folder, of its origin and joint origins (origins), or of the root's Annotations folder: a hidden folder hides all it holds. The Joints folder (joints) is hidden until shown: shown, it draws the frames of every joint of the component. Its reference: model\_reference \{"command": "set\_folder\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_folder_visible" ` | Yes |  |  |
| ` folder ` | ` string ` | Yes | The folder | enum: ` ["bodies", "sketches", "construction", "annotations", "origins", "joints"] ` |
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
  "description": "The eye of a component's Bodies, Sketches or Construction folder, of its origin and joint origins (origins), or of the root's Annotations folder: a hidden folder hides all it holds. The Joints folder (joints) is hidden until shown: shown, it draws the frames of every joint of the component. Its reference: model_reference {\"command\": \"set_folder_visible\"}.",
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
        "origins",
        "joints"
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Visibility and display > The eyes of a component's folders

| Command | Fields | Result |
|---|---|---|
| `set_folder_visible` | `component` (an id such as `C1` or a component's name; left out: the root, `C0`), `folder` (`bodies`, `sketches`, `construction`, `origins`, `joints`, or the root's `annotations`), `visible` | undo step `Hide Sketches` / `Show Bodies` / `Hide Construction` / `Hide Annotations` / `Show Origins of Plate` / `Hide Origins of Plate` (the root's without a name) / `Show Joints` / `Hide Joints`; a component that is not there is refused, and `annotations` of another component than the root (`only the root has an Annotations folder`) |

## Options of inserted components

- **Options belong to the component.** All of its occurrences share them;
  a second configuration is a second component (both use one source).
  `set_component_parameters` with `occurrence` moves that occurrence to
  the component of the new values (one the design has, else a new one),
  and a component left without occurrences goes; without it, the
  component's variants change too. A component made this way for one
  occurrence of a linked design, and those inside it, have their origins
  hidden or shown (`set_folder_visible` with `origins`) as those they came
  from; one the design has keeps its own setting. The stored properties of
  the component it came from are given to a component made this way, not to
  one the design has. A source that keeps values per
  occurrence (`per_occurrence` user parameters) takes them with
  `set_occurrence_parameters`.

### Joints > Joints drawn in the view

```json
{"cmd": "set_joint_shown", "joint": "F7", "shown": true}
{"cmd": "set_folder_visible", "component": "C1", "folder": "joints", "visible": true}
```

- `set_folder_visible` takes `joints`: the component's Joints folder,
  `Show Joints`, `Hide Joints`. Unlike the other folders it is hidden
  until its eye shows it, so a design file without the folder's state
  draws no joint.

## An occurrence's origin drawn by its eye

- **What else decides.** The model keeps the eye only; the application
  draws the origin while View › Show › Origins shows origins (in the whole
  design and in the occurrences on the path, `set_view_show`), the root's
  Origin folder is shown (`set_origin_visible`), the component's own
  origins are shown (`set_folder_visible`, folder `origins`), the
  occurrence and those above it are shown and Isolate keeps it. While the
  component is the active one its origin is drawn as before, at the
  occurrence where its sketches are shown, whatever its eyes say.

### Mount frames > Origins of inserted components

A component's origin and joint origins can be hidden for it alone: the
display's folder `origins` (`set_folder_visible` with `"folder":
"origins"`, labelled `Show Origins of <component>` / `Hide Origins of
<component>`, an undo step that recomputes nothing; the `document` query's
`display.folders.<component>.origins`, saved with the design).
`insert_component` takes `show_origins`: left out, a library component's
are hidden and a design file's shown; `false` hides a file's too, `true`
shows a library component's. The setting is part of the insert's own undo
step and applies to the components the insert makes (not to another
occurrence of one the design had). Hidden, they are not drawn or picked in
the view; placing by them, Joint and the queries work as when shown.
`mount_preview` takes `show_origins` and does not use it.
