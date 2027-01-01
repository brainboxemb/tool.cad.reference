{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_origin_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_origin_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_origin_visible.json)

Visibility and display

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_origin_visible.json)

## Native command JSON Schema

Shows or hides the root's origin planes, axes and point. Its reference: model\_reference \{"command": "set\_origin\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_origin_visible" ` | Yes |  |  |
| ` visible ` | ` boolean ` | Yes | Shown or hidden |  |
| ` opening ` | ` boolean ` | No | As a new design opens: no undo step, no new revision | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_origin_visible",
    "visible": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Shows or hides the root's origin planes, axes and point. Its reference: model_reference {\"command\": \"set_origin_visible\"}.",
  "examples": [
    {
      "cmd": "set_origin_visible",
      "visible": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_origin_visible"
    },
    "opening": {
      "default": false,
      "description": "As a new design opens: no undo step, no new revision",
      "type": "boolean"
    },
    "visible": {
      "description": "Shown or hidden",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "visible"
  ],
  "title": "set_origin_visible",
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

Visibility and display

| Command | Fields | Result |
|---|---|---|
| `set_origin_visible` | `visible`, `opening` (default false: an undo step; true: as a new design opens, with no undo step and no new revision, so the document stays as modified as it was; the application shows the origin of every new design it opens so) | the root's Origin folder shown or hidden; undo step `Show Origin` / `Hide Origin` |

## An occurrence's origin drawn by its eye

- **Per occurrence path.** A component placed in a subassembly that is
  placed twice has two paths (`O1/O2`, `O3/O2`), each with its eye. An
  occurrence given by its uid or name alone that is placed in more than
  one place is refused (`the occurrence is placed in more than one place:
  give its path from the root`), as one that is not there (`there is no
  such occurrence`); the root is refused too (`the design's own origin
  has the Origin folder's light bulb: give an occurrence`), whose origin
  `set_origin_visible` shows.

- **What else decides.** The model keeps the eye only; the application
  draws the origin while View › Show › Origins shows origins (in the whole
  design and in the occurrences on the path, `set_view_show`), the root's
  Origin folder is shown (`set_origin_visible`), the component's own
  origins are shown (`set_folder_visible`, folder `origins`), the
  occurrence and those above it are shown and Isolate keeps it. While the
  component is the active one its origin is drawn as before, at the
  occurrence where its sketches are shown, whatever its eyes say.

### Visibility and display > View › Show of the whole design

- A hidden kind is left out of the view in every component, linked ones
  included: `origins` the design's origin planes, axes and point and the
  joint origins, `planes` the construction planes, `axes` the construction
  axes and coordinate systems, `points` the construction points, `curves`
  the Intersection Curves and the other curve features drawn with the
  construction geometry, `planar_sketches` and `sketches_3d` the sketches,
  `surface_bodies` and `mesh_bodies` the bodies of those kinds (by the
  kernel's kind, the `bodies` query's `kind`: `sheet` and `mesh`), `joints`
  the frames of joints and as-built joints, `annotations` the design's
  annotations. A hidden surface or mesh body is not `visible` in the
  `instances` query and not `shown`: File › Export's Visible bodies leaves
  it out. No light bulb (`set_feature_visible`, `set_body_visible`,
  `set_occurrence_visible`, `set_origin_visible`) changes: showing the kind
  again shows what the light bulbs show.
