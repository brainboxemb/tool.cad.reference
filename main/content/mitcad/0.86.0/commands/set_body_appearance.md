{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_body_appearance",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_body_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_body_appearance.json)

Commands \> Visibility and display

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_body_appearance.json)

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
| `set_body_appearance` | `uid`, `appearance` (an id of the library or the document, see [Appearances](#appearances), or null for the default look), or `expression` (a text naming the appearance; [Bindings](commands-2.md#bindings-values-from-expressions)) | |

Bindings: values from expressions

| Command | `expression` | Undo step |
|---|---|---|
| `set_body_appearance` | a text: an appearance id, else the name of one appearance (`switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`) | `Set Appearance of Body1` |

A filament's colour is its appearance

| Command | Fields | Result |
|---|---|---|
| `set_body_appearance` | as in [Appearances](commands.md#appearances) | `{}`; one undo step `Set Appearance of Body1`, with the material's list when the appearance joins it |

### Commands > Appearances

How bodies look (mitcad#46, `core/model-base/src/appearance.rs`,
`core/model/src/document/appearances.rs`): a physically based parameter
set, a subset of OpenPBR's and the Principled BSDF's. MitCad's library is
built in and read-only; a document keeps appearances of its own, saved in
the design file. A body names its appearance by id
(`set_body_appearance`), and single faces can have their own
([Appearances of faces](#appearances-of-faces), mitcad#53).

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The import gives the replayed bodies the file's appearances and
materials, after the replay (part of its undo step):

- A body gets its file body's appearance (`set_body_appearance`): the
  stored body the final comparison matched it with. Faces with
  appearances of their own get theirs (`set_face_appearance`): the faces
  of the replayed body through the stored face's point (every piece of a
  face the replay splits).

## New bodies take their source's material and appearance

A copy's own material or appearance (`set_body_material`,
`set_body_appearance`) stays its own through edits of the pattern and
reopening; a copy the pattern makes anew (a larger count) takes the
source's. `set_body_material` with no material and the material's
appearance (`replace`, or left out on an appearance not set by hand) on
such a body clears its appearance too, so that it takes its source's
material and look again. The Envelope's one-time hand-over of its
source's appearance (mitcad#1271) stays, and finds a copy's appearance
through its source.

## A filament's colour is its appearance

- **Outside the list.** An appearance a body gets outside the list of the
  design's material it is made of joins that list for the design, in the
  same undo step: `set_body_appearance` (the Appearance command; not an
  `expression`), `set_body_material` and `set_component_material` with an
  `appearance_id`. A built-in material cannot change in a design: its list
  stays, and the body's appearance counts as set by hand. The model's own
  `set_body_appearance` (imports) adds nothing.
