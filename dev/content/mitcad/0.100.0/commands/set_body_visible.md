{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_body_visible",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_body_visible.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_body_visible.json)

Visibility and display

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_body_visible.json)

## Native command JSON Schema

Shows or hides a body, or makes its visibility follow a condition; one of visible and expression. Its reference: model\_reference \{"command": "set\_body\_visible"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_visible" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body (its uid, F2.b0) | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` expression ` | ` string ` | No | Instead of visible: a condition the visibility follows (Lid == 'Yes'); "" removes it |  |
| ` visible ` | ` boolean ` | No | Shown or hidden |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_body_visible",
    "uid": "F2.b0",
    "visible": false
  },
  {
    "cmd": "set_body_visible",
    "expression": "Lid == 'Yes'",
    "uid": "F2.b0"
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
    },
    {
      "cmd": "set_body_visible",
      "expression": "Lid == 'Yes'",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_body_visible"
    },
    "expression": {
      "description": "Instead of visible: a condition the visibility follows (Lid == 'Yes'); \"\" removes it",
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
| `set_body_visible` | `uid`, `visible`, or `expression`: a condition of parameters, the body shown while it holds (Show When; [Bindings](core.md#bindings-values-from-expressions)) | undo step `Hide Body1` / `Show Body1`, `Show Body1 When` with `expression`; the body must exist at the marker |

## Bindings: values from expressions

| Set by | `expression` | Undo step |
|---|---|---|
| `set_body_appearance` | a text: an appearance id, else the name of one appearance (`switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`) | `Set Appearance of Body1` |
| `set_face_appearance` | as above, for the faces given | `Set Appearance of Face of Body1` |
| `set_body_material` | a text: a material id, else the name of one material | `Set Material of Body1` |
| `set_body_visible` | a condition: shown while it holds | `Show Body1 When` |

```json
{"cmd": "suppress_feature", "uid": "F3", "expression": "Holes == 'No'"}
{"cmd": "set_body_visible", "uid": "F2.b0", "expression": "Lid == 'Yes'"}
{"cmd": "set_occurrence_visible", "occurrence": "O1", "expression": "w > 40 mm"}
```

#### Feature definitions > thicken > Hiding the thickened surface bodies

A command that makes a `thicken` start to thicken a surface body
(`add_feature` of a Thicken, or an `edit_feature` that gives one a body of
`bodies` it did not thicken before) hides that body in the same undo step,
so that the view shows the solid made of it, as a sketch hides when a
feature first uses it: the body's `visible` becomes false (the `bodies`
query lists it with `"visible": false`). The body stays in the design with
its faces and their names; Undo shows it again, and `set_body_visible`
shows it.

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step, so that the view
shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`),
keeps it. So does a body of which only some faces are thickened (`faces`);
one whose picked faces are all it has hides. The `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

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

### Visibility and display > The eyes of a component's folders

- A hidden folder leaves everything in it out of the view: `bodies` the
  component's bodies (the `instances` query and what reads it, as an
  occurrence's light bulb does; the command previews too), `sketches` its
  sketches (planar and 3D), `construction` its construction planes, axes,
  points and Intersection Curves, `origins` the component's origin and
  joint origins. The component's folder is one for all its occurrences.
  No item's own light bulb (`set_feature_visible`, `set_body_visible`)
  and no body's Show When condition changes, and they can still be
  changed while the folder is hidden: showing the folder again shows what
  they show.
