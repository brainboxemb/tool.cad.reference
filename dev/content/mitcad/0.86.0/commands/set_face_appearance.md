{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "set_face_appearance",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/set_face_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/set_face_appearance.json)

Commands \> Appearances of faces

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/set_face_appearance.json)

## Native command JSON Schema

Sets the appearance of faces of a body. Its reference: model\_reference \{"command": "set\_face\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_face_appearance" ` | Yes |  |  |
| ` faces ` | ` array ` of (` string `) | Yes | The faces' topological names at the marker (F2:side(c1\[c4,c2\])) |  |
| ` uid ` | ` string ` | Yes | The body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` appearance ` | ` string \| null ` | No | An appearance's id; null or left out: the faces show the body's again |  |
| ` expression ` | ` string ` | No | Instead of appearance: an expression whose text names it, which it then follows (model\_reference \{"section": "Bindings: values from expressions"\}); "" removes it |  |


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
    }
  ],
  "properties": {
    "appearance": {
      "description": "An appearance's id; null or left out: the faces show the body's again",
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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `set_face_appearance` | `uid` (body), `faces` (topological names of faces of the body at the marker, `F2:side(c1[c4,c2])`), `appearance` (an id, or null: the faces show the body's again), or `expression` ([Bindings](commands-2.md#bindings-values-from-expressions)) | undo step `Set Appearance of Face of Body1` / `Set Appearance of 2 Faces of Body1` / `Clear Appearance of Face of Body1` unless nothing changes; faces that are not there and names that are no face names are refused |

Bindings: values from expressions

| Command | `expression` | Undo step |
|---|---|---|
| `set_face_appearance` | as above, for the faces given | `Set Appearance of Face of Body1` |

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The import gives the replayed bodies the file's appearances and
materials, after the replay (part of its undo step):

- A body gets its file body's appearance (`set_body_appearance`): the
  stored body the final comparison matched it with. Faces with
  appearances of their own get theirs (`set_face_appearance`): the faces
  of the replayed body through the stored face's point (every piece of a
  face the replay splits).

### Import and export > FreeCAD import (.FCStd)

What the document gets:

- Colours (mitcad#793), of stored bodies and of those the history makes
  alike: each colour of FreeCAD's view (0.21 `ShapeColor`, `Transparency`
  and `DiffuseColor` per face; 1.0 `ShapeAppearance`, one material or one
  per face) is one document appearance, `FreeCAD colour <r> <g> <b>` (with
  its opacity when not opaque), made once however many bodies and faces
  have it (`appearances` in the report). A body gets its object's colour
  (with colours per face the one most faces have), FreeCAD's default grey
  none; a face of another colour gets that colour's appearance
  (`set_face_appearance`): on a stored body the face at FreeCAD's index,
  on a rebuilt one (also one ending in a fallback) the face of the same
  geometry, found as references are; faces not found (merged by FreeCAD's
  `Refine`) are counted in a warning. The report's bodies give
  `appearance` and `face_appearances`. No physical materials.

### Import and export > Faces coloured on their own in STEP and IGES files

- **Import** (`import_file`, flat or as components): the body's colour is
  as before (its part's or instance's colour, else the colour most of its
  faces have). The reader gives, per body, the faces whose own colour
  differs from it, by the face's index in the body's shape
  (`ImportBody::face_colors`; IGES faces that are sewn into bodies keep
  their colours through the sewing, and a body sewn from single faces takes
  the colour most of its faces have). The base feature names face `i` of
  its bodies `<feature>:import(<first_face + i>)`; each colour becomes one
  document appearance named `Imported color <r> <g> <b>` (its sRGB bytes,
  0 to 255) in that colour, made once for all the faces of the import that
  have it (one of the design's of that name and colour is used again), and
  each body's faces of one colour get it with one `set_face_appearance`.
  A face of the body's own colour (to the byte) gets none. All of it is
  part of the import's one undo step (`Import bracket.step`). A face index
  the body does not have is counted in a warning (`Block: 1 faces of their
  own color not found in the body: left in the body's color`); a face
  appearance that cannot be set is a warning too.

### Import and export > Faces coloured on their own in 3MF files

A body whose faces have appearances of their own (lettering in gold on a
white sign: `set_face_appearance`, or faces an import coloured) is written
to a 3MF file in the colours the view shows: the mesh object refers to
the body's colour as before (`pid`, `pindex`), and each triangle of such a
face names the face's colour as its own (`<triangle ... pid="1" p1="k"/>`,
the core specification's triangle properties), so that a slicer that reads
colours shows the faces as the design does.

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Painted faces** (mitcad#2926): a face with an appearance of its own
  in the source design (`set_face_appearance`) shows it in the linked
  body too, when the link is made and when it is read again, also in a
  design linked with its components (mitcad#2209, mitcad#2429). The
  source's face names are found on the body's shape there; each face
  found is the linked face `<feature>:import(<n>)` at the same place
  among the body's faces (`n`: the body's first face plus that place).
  The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link
  is read again, a face whose appearance is still the one its source
  gave (or that has none where the source gave none) takes the new one,
  or loses it when the source's face shows its body's look again; a
  face painted on the linked body by hand (`set_face_appearance`) or
  bound to an expression keeps its own. The other faces show the body's
  appearance. A component linked with options (a derived part,
  mitcad#2940) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face
  has there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length
  (its library's `build` names the length's parameter) is the part's end
  face `<part>:end_a` or `<part>:end_b`, as the part names it. The
  link's `given` records them per body (`faces`: appearance ids by the
  part's face name).

### BUILD: timber construction > Library metadata the model reads

A part is **timber** when its merged block's `kind` is `timber`; a design
**has timber** when one of its BUILD parts is. A placed part whose block
names a `material` (timber, sheets, their brackets and screws) takes its
source's body appearance and material, when the source's bodies that set
one set the same (a document appearance of the source is copied in); slot
profiles keep their look. A cut-to-length part whose source gives the caps
of its extrusion (`<F>:start(...)`, `<F>:end(...)`, its faces at z = 0 and
L) one face appearance (`set_face_appearance`; the timber's end grain,
mitcad#484) shows it on its end faces, `<F>:end_a` and `<F>:end_b`, square
or cut at an angle.
