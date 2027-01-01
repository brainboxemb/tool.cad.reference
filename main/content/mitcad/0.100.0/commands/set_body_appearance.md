{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_body_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_body_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_body_appearance.json)

Appearances

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_body_appearance.json)

## Native command JSON Schema

Sets a body's appearance (an appearance outside its material's list joins it). Its reference: model\_reference \{"command": "set\_body\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_body_appearance" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` appearance ` | ` string \| null ` | No | An appearance of the library or the document by id; null or left out: the default look |  |
| ` expression ` | ` string ` | No | Instead of appearance: an expression whose text names it, which it then follows (model\_reference \{"section": "Bindings: values from expressions"\}); "" removes it |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "appearance": "paint_black",
    "cmd": "set_body_appearance",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a body's appearance (an appearance outside its material's list joins it). Its reference: model_reference {\"command\": \"set_body_appearance\"}.",
  "examples": [
    {
      "appearance": "paint_black",
      "cmd": "set_body_appearance",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "appearance": {
      "description": "An appearance of the library or the document by id; null or left out: the default look",
      "type": [
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "set_body_appearance"
    },
    "expression": {
      "description": "Instead of appearance: an expression whose text names it, which it then follows (model_reference {\"section\": \"Bindings: values from expressions\"}); \"\" removes it",
      "type": "string"
    },
    "uid": {
      "description": "The body",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_body_appearance",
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

Appearances

| Command | Fields | Result |
|---|---|---|
| `set_body_appearance` | `uid`, `appearance` (an id of the library or the document, or null for the default look), or `expression` (a text: an appearance id, else the name of one appearance, `switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Appearance of Body1`; an appearance outside the list of the design's material the body is made of joins that list in the same step ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |

## Bindings: values from expressions

| Set by | `expression` | Undo step |
|---|---|---|
| `set_body_appearance` | a text: an appearance id, else the name of one appearance (`switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`) | `Set Appearance of Body1` |
| `set_face_appearance` | as above, for the faces given | `Set Appearance of Face of Body1` |
| `set_body_material` | a text: a material id, else the name of one material | `Set Material of Body1` |
| `set_body_visible` | a condition: shown while it holds | `Show Body1 When` |

### Bodies > Material and appearance of new bodies

A copy's own material or appearance (`set_body_material`,
`set_body_appearance`) stays its own through edits of the pattern and
reopening; a copy the pattern makes anew (a larger count) takes the
source's. `set_body_material` with no material and the material's
appearance (`replace`, or left out on an appearance not set by hand) on
such a body clears its appearance too, so that it takes its source's
material and look again. An [envelope](#envelope) takes its source's
appearance once, when it is added, and finds a copy's appearance through
its source.

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The import gives the replayed bodies the file's appearances and
materials, after the replay (part of its undo step):

- A body gets its file body's appearance (`set_body_appearance`): the
  stored body the final comparison matched it with. Faces with
  appearances of their own get theirs (`set_face_appearance`): the faces
  of the replayed body through the stored face's point (every piece of a
  face the replay splits).

## A filament's colour is its appearance

- **Outside the list.** An appearance a body gets outside the list of the
  design's material it is made of joins that list for the design, in the
  same undo step: `set_body_appearance` (the Appearance command; not an
  `expression`), `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its list
  stays, and the body's appearance counts as set by hand. The model's own
  `set_body_appearance` (imports) adds nothing.

### Appearances > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `set_face_appearance` | `uid` (body), `faces` (topological names of faces of the body at the marker, `F2:side(c1[c4,c2])`), `appearance` (an id, or null: the faces show the body's again), or `expression` (as `set_body_appearance`'s, for the faces given; [Bindings](core.md#bindings-values-from-expressions)); `filament_material` (with `appearance`: the material the faces print in, or null for the body's again; [Filament materials of single faces](#filament-materials-of-single-faces)) | undo step `Set Appearance of Face of Body1` / `Set Appearance of 2 Faces of Body1` / `Clear Appearance of Face of Body1` unless nothing changes; faces that are not there, names that are no face names and a name an appearance was assigned by that finds several faces now are refused |
| `clear_face_appearances` | `uid` | undo step `Clear Face Appearances of Body1` unless the body has none |

### Materials > A body's appearance and its material

- **Outside the list:** an appearance a body gets outside the list of the
  design's material it is made of joins that list, in the same undo step:
  `set_body_appearance` (the Appearance command; not an `expression`),
  `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its
  list stays, and the body's appearance counts as set by hand. The
  model's own `set_body_appearance` (imports) adds nothing.
