{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_face_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_face_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_face_appearance.json)

Appearances \> Appearances of faces

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_face_appearance.json)

## Native command JSON Schema

Sets the appearance of faces of a body. Its reference: model\_reference \{"command": "set\_face\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_face_appearance" ` | Yes |  |  |
| ` faces ` | ` array ` of (` string `) | Yes | The faces' topological names at the marker (F2:side(c1\[c4,c2\])) |  |
| ` uid ` | ` string ` | Yes | The body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` appearance ` | ` string \| null ` | No | An appearance's id; null or left out: the faces show the body's again (and lose their filament material) |  |
| ` expression ` | ` string ` | No | Instead of appearance: an expression whose text names it, which it then follows (model\_reference \{"section": "Bindings: values from expressions"\}); "" removes it |  |
| ` filament_material ` | ` string \| null ` | No | The material the faces print in, in their appearance's color, in a slicer's project (a material id, given with appearance); null: the body's material again; left out: each face keeps its own. The bodies query lists it in face\_appearances |  |


### Structure: ` faces `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "appearance": "paint_red",
    "cmd": "set_face_appearance",
    "faces": [
      "F2:top"
    ],
    "uid": "F2.b0"
  },
  {
    "appearance": "pla_yellow",
    "cmd": "set_face_appearance",
    "faces": [
      "F2:top"
    ],
    "filament_material": "pla_translucent",
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the appearance of faces of a body. Its reference: model_reference {\"command\": \"set_face_appearance\"}.",
  "examples": [
    {
      "appearance": "paint_red",
      "cmd": "set_face_appearance",
      "faces": [
        "F2:top"
      ],
      "uid": "F2.b0"
    },
    {
      "appearance": "pla_yellow",
      "cmd": "set_face_appearance",
      "faces": [
        "F2:top"
      ],
      "filament_material": "pla_translucent",
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "appearance": {
      "description": "An appearance's id; null or left out: the faces show the body's again (and lose their filament material)",
      "type": [
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "set_face_appearance"
    },
    "expression": {
      "description": "Instead of appearance: an expression whose text names it, which it then follows (model_reference {\"section\": \"Bindings: values from expressions\"}); \"\" removes it",
      "type": "string"
    },
    "faces": {
      "description": "The faces' topological names at the marker (F2:side(c1[c4,c2]))",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "filament_material": {
      "description": "The material the faces print in, in their appearance's color, in a slicer's project (a material id, given with appearance); null: the body's material again; left out: each face keeps its own. The bodies query lists it in face_appearances",
      "type": [
        "string",
        "null"
      ]
    },
    "uid": {
      "description": "The body",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid",
    "faces"
  ],
  "title": "set_face_appearance",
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

Appearances > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `set_face_appearance` | `uid` (body), `faces` (topological names of faces of the body at the marker, `F2:side(c1[c4,c2])`), `appearance` (an id, or null: the faces show the body's again), or `expression` (as `set_body_appearance`'s, for the faces given; [Bindings](core.md#bindings-values-from-expressions)); `filament_material` (with `appearance`: the material the faces print in, or null for the body's again; [Filament materials of single faces](#filament-materials-of-single-faces)) | undo step `Set Appearance of Face of Body1` / `Set Appearance of 2 Faces of Body1` / `Clear Appearance of Face of Body1` unless nothing changes; faces that are not there, names that are no face names and a name an appearance was assigned by that finds several faces now are refused |

## Bindings: values from expressions

| Set by | `expression` | Undo step |
|---|---|---|
| `set_body_appearance` | a text: an appearance id, else the name of one appearance (`switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`) | `Set Appearance of Body1` |
| `set_face_appearance` | as above, for the faces given | `Set Appearance of Face of Body1` |
| `set_body_material` | a text: a material id, else the name of one material | `Set Material of Body1` |
| `set_body_visible` | a condition: shown while it holds | `Show Body1 When` |

## Faces keeping tool appearances

- **Which look.** A face with an appearance of its own on the result
  (`set_face_appearance`) shows it, and so does a face that follows a
  feature's appearance ([Appearances that follow a feature's
  faces](app-and-agents.md#appearances-that-follow-a-features-faces)):
  neither is listed as kept. Otherwise it shows the look of the
  tool face it came from: that face's own appearance on the tool, else
  the look that face keeps in turn from an earlier such combine (a chain
  is followed back), else the tool's appearance (its own, the body it was
  made from, its component's, or its material's). A face of several tools
  (merged from their faces) shows their look only where they all have the
  same one; otherwise it keeps the target's: no tool wins by its place in
  the list. A face whose look is the result's own is not listed.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Painted faces:** a face that shows another appearance than its body in
  the source design shows it in the linked body too, when the
  link is made and when it is read again, also in a design linked with its
  components: one of its own (`set_face_appearance`), that of a feature
  whose face it is (`set_feature_appearance`), or the look it keeps of the
  body it came from (`keep_appearances` of a Combine and other features).
  Each such face is found on the body's shape
  there; it is the linked face `<feature>:import(<n>)` at the
  same place among the body's faces (`n`: the body's first face plus that
  place). The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link is read again, a face whose appearance
  is still the one its source gave (or that has none where the source
  gave none) takes the new one, or loses it when the source's face shows
  its body's look again; a face painted on the linked body by hand
  (`set_face_appearance`) or bound to an expression keeps its own. The
  other faces show the body's appearance. A component linked with options
  (a derived part) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face has
  there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length (its
  library's `build` names the length's parameter) is the part's end face
  `<part>:end_a` or `<part>:end_b`, as the part names it. The link's
  `given` records them per body (`faces`: appearance ids by the part's
  face name).

- **Filament materials of painted faces:** the filament material of a face
  (`filament_material` of `set_face_appearance`) comes with the face's
  appearance, as a definition brought in as a body's material is, and is
  recorded beside it (`face_materials` of the base body's entry, by `n`, or
  of the link's `given`, by the part's face name). When the link is read
  again it follows the source, unless the face has another appearance,
  another filament material, or none, set here. A design saved before takes
  these materials, and the looks of features and of Keep Appearances, when
  the linked file has next changed.

#### Import and export > Colours of STEP and IGES files > Body and face colours on import

- **Faces of their own colour:** the reader gives, per body, the faces
  whose own colour differs from the body's, by the face's index in the
  body's shape (`ImportBody::face_colors`; IGES faces that are sewn into
  bodies keep their colours through the sewing, and a body sewn from
  single faces takes the colour most of its faces have). The base feature
  names face `i` of its bodies `<feature>:import(<first_face + i>)`; each
  body's faces of one colour get the appearance of that colour with one
  `set_face_appearance`. A face of the body's own colour (to the byte)
  gets none.

#### Import and export > 3MF > Faces coloured on their own in 3MF files

A body whose faces have appearances of their own (lettering in gold on a
white sign: `set_face_appearance`, or faces an import coloured) is written
to a 3MF file in the colours the view shows: the mesh object refers to
the body's colour (`pid`, `pindex`), and each triangle of such a face
names the face's colour as its own (`<triangle ... pid="1" p1="k"/>`, the
core specification's triangle properties), so that a slicer that reads
colours shows the faces as the design does.

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The import gives the replayed bodies the file's appearances and
materials, after the replay (part of its undo step):

- A body gets its file body's appearance (`set_body_appearance`): the
  stored body the final comparison matched it with. Faces with
  appearances of their own get theirs (`set_face_appearance`): the faces
  of the replayed body through the stored face's point (every piece of a
  face the replay splits).

#### Import and export > FreeCAD import (.FCStd) > FreeCAD components, bodies and colours

- Colours, of stored bodies and of those the history makes alike: each
  colour of FreeCAD's view (0.21 `ShapeColor`, `Transparency` and
  `DiffuseColor` per face; 1.0 `ShapeAppearance`, one material or one
  per face) is one document appearance, `FreeCAD colour <r> <g> <b>`
  (with its opacity when not opaque), made once however many bodies and
  faces have it (`appearances` in the report). A body gets its object's
  colour (with colours per face the one most faces have), FreeCAD's
  default grey none; a face of another colour gets that colour's
  appearance (`set_face_appearance`): on a stored body the face at
  FreeCAD's index, on a rebuilt one (also one ending in a fallback) the
  face of the same geometry, found as references are; faces not found
  (merged by FreeCAD's `Refine`) are counted in a warning. The report's
  bodies give `appearance` and `face_appearances`. No physical
  materials.

### BUILD: timber construction > Library metadata the model reads

A part is **timber** when its merged block's `kind` is `timber`; a design
**has timber** when one of its BUILD parts is. A placed part whose block
names a `material` (timber, sheets, their brackets and screws) takes its
source's body appearance and material, when the source's bodies that set
one set the same (a document appearance of the source is copied in); slot
profiles keep their look. A cut-to-length part whose source gives the caps
of its extrusion (`<F>:start(...)`, `<F>:end(...)`, its faces at z = 0 and
L) one face appearance (`set_face_appearance`; the timber's end grain)
shows it on its end faces, `<F>:end_a` and `<F>:end_b`, square
or cut at an angle.

### Appearances > Appearances of faces

- A renamed face is changed and cleared by either name, the one its
  appearance was assigned by (`face`) or the one it has now (`faces`): the
  one entry it shows changes or goes, with its filament material and its
  expression. Where the name assigned finds several faces (a sketch edit
  that cuts the side face in two), `set_face_appearance` refuses that name;
  one of the faces by the name it has now changes alone, and the others keep
  the appearance, listed by the names they have now.

- The wall of a hole that an ordinary feature cut into a sheet has two names
  ([Names after a sketch
  change](core.md#names-after-a-sketch-change)). Its
  appearance is kept by the cut's own, `F5:side(c1)`, whichever name
  `set_face_appearance` is given, so `face` can differ from the name given;
  `faces` has the name the wall has at the marker. The appearance stays when
  a Sheet Cut comes, is suppressed or is deleted, and either name changes or
  clears it. The filament material, the print appearance, the print bed
  face, support regions and an appearance that follows the cut's faces
  (`set_feature_appearance`) find the wall the same way.

### Appearances that follow a feature's faces > Filament materials of single faces

- **Set and clear.** `set_face_appearance` takes `filament_material`
  beside `appearance`: a material id (the design's or a built-in one) sets
  it for the faces given, `null` takes it away (the faces print in the
  body's material again, their appearance stays), and left out each face
  keeps the material it has. It is part of the same undo step as the
  appearance (`Set Appearance of Face of Body1`). A material goes with the
  face's appearance: `appearance` null (or left out) takes the faces'
  materials away too, and so does `clear_face_appearances`; a
  `filament_material` without `appearance`, or beside `expression`, and a
  material the design does not have are refused.
