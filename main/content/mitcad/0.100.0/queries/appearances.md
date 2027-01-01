{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "appearances",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/appearances.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/appearances.json)

Appearances

## Native reference text

Appearances

| Query | Fields | Result |
|---|---|---|
| `appearances` | `ids` (optional: only these appearance ids) | the library's appearances in the application's order, then the document's, each: `id`, `name`, the parameters, `library` (true for the built-in ones), `display_color`, `class`, `bodies`, `faces`, `online_texture` (below) |

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `cam` | left out when nothing of the CAM differs: `setups` (in `to`'s order, deleted ones where they were), `machines`, `nests`, `posts` and `holders`. Each change: the item's id (`cam_setup`, `cam_operation`, `cam_pattern` with one of its operations' ids, `cam_machine` with its name, `cam_tool` with its number, `cam_nest`, `cam_post`, `cam_holder`), `kind` (also `moved`), `name`, `moved`, `place` (`added after Pocket 1`), `fields` (`field`, `label`, `from`, `to`, `from_text`, `to_text`, `text`), `items` (a setup's operations and patterns, a machine's tools), `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

## Library textures

```json
{"query": "appearances"}
{"cmd": "embed_library_texture", "appearance": "wood_walnut", "texture": {"path": "walnut_veneer_diff_2k.jpg", "data": "<base64>", "size": [1800, 1800], "rotation": 1.5708, "projection": "grain", "normal": {"path": "walnut_veneer_nor_gl_2k.jpg", "data": "<base64>"}, "source": {"id": "polyhaven", "asset": "walnut_veneer", "resolution": "2k", "license": "CC0-1.0", "url": "https://polyhaven.com/a/walnut_veneer"}}}
{"cmd": "embed_library_texture", "appearance": "wood_walnut", "texture": null}
```

- The `appearances` query lists such a look with `online_texture`:
  `source` (`polyhaven`, `ambientcg`), `source_name` (`Poly Haven`,
  `ambientCG`), `asset` (the set's id there), `url` (its page), `license`
  (`CC0-1.0`), `resolution` (`2k`, the one fetched), `size` (one repeat,
  mm, `[s, s]`), `rotation` (radians: a quarter turn where the set's grain
  runs along its images' height), `projection` (`grain` for the woods and
  panels, `box` for the others), `bytes` (the download at that resolution,
  as the sources listed it), `embedded` (the design has the set), `amount`
  (mm: how high the relief of its height image stands, 0 for a set whose
  image is flat) and `height_image` (the design's set has that image, its
  `displacement`; a set of an older design may have none: the
  application embeds the set again with it when
  [Print Appearance](printing.md#print-appearances) needs it). Looks
  with a plain surface (the gloss paints, glass, the smooth plastics,
  filaments and resins, the emissive look) have none.

- An embedded set is the look's texture in this design: the `appearances`
  query lists the look (still `library`) with that texture, its images as
  `"embedded": true` with their digests, `appearance_image` gives them,
  and the views, the renderer and the exports use them. The look keeps the
  library's colour and other parameters: its colour stays the colour of
  drawings, exports and wherever textures are not drawn. A copy of the
  look (`create_appearance` with `based_on`) takes the set. A look with a
  built-in texture (the woods and panels) shows the fetched set instead.

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

- `appearance`: the body's, as the `appearances` query lists one (without
  `bodies`, `faces` and `features`), in the row and the values asked for;
  null for the default look. It is the appearance `insert_component` gives
  the body.

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`), the
`verdict` of all its designs ([Import reports](#import-reports)) and
`report`, per design (`report.designs[]`):

- `references` (the documents the design refers to), `appearances`,
  `upright` for a design modelled with another up direction (all three
  below), `stopped` when the import was stopped, `low_memory` when it ran
  low on memory;

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden; left out when
none), `appearances` (each made: `id`, `name`, `asset`, `schema`,
`preset`, `base_color`, `notes` on what MitCad's parameters do not hold
— translucency, emission, bump maps, an image's offset — and `texture`:
the image the colour comes from, as the file names it, with its `size` and
`offset` in mm and `rotation`; `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`; and
`missing_images`: those of all these images that the file does not hold,
left out when none; the others are the user's own, embedded in the
appearance unless a note says why not),
`physical_materials` (`asset`, `preset`, `name`, `category`,
`classification`, `density` kg/m³, `mitcad`, `bodies`) and `gaps` (what
did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`, and where images are missing a
line `appearance images not in the file: <appearance> (<image>, …), …`.
Left out when the file has none.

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

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `appearances` (the colours made);

### Import and export > IFC import

The command's result: `file`, `products`, `bodies` and `report`:
`format` (`ifc`), `file`, `schema` (`IFC2X3`, `IFC4`, `IFC4X3`),
`schema_name`, `view_definition`, `originating_system`, `project`,
`length_unit`, `angle_unit`, `units` (the document's units when set),
`products` (each: `id`, `global_id`, `kind`, `class`, `name`,
`outcome`, `component`, `bodies`, `occurrences`, `features`,
`parametric` and `stored` (item kinds), `volume`, `quantity`,
`quantity_difference`, `notes`), `outcomes` (products per outcome),
`maps` (each: `map`, `name`, `component`, `occurrences`, `bodies`,
`volume`, `notes`), `components`, `storey_planes`, `grid_axes`,
`appearances`, `features`, `bodies`, `quantities` (`compared`, `agree`,
`worst`, `differ`), `total_volume` (mm³, each map's bodies counted once
per occurrence), `warnings`, `low_memory`, `seconds`, `read_seconds`,
`instances`, `left_out_instances`, `text_report`.

#### Import and export > .rvt import > The .rvt import's result

The command's result: `file`, `design` (the family's name, else the
file's), `bodies` and `report`: `format` (`rvt` or `rfa`), `kind`
(`project`, `family`), `release` and `build` (from `BasicFileInfo`),
`family` and `family_categories` (a family's `PartAtom`),
`external_files` (linked models and other files by name: `name`, `kind`,
`element`), `preview` (`bytes`, `size`), `schema` (`classes`,
`id_width`, `unknown_encodings`), `elements` (`declared`,
`with_records`, `walked`, `read_in_part`, `not_read`), `levels` (`id`,
`name`, `elevation` mm), `materials` (count), `import` (projects:
`levels` with `id`, `name`, `elevation`, `component`, `feature`, `link`,
`features`, `bodies`, `meshes`, `boxes`; `features` and `built` (elements
built as features, by kind), `fallbacks` (elements of those kinds that
came in as meshes or boxes), `reference`, `reference_agree` (the
reference's solids agreed with, by IFC class) and `reference_unmatched`
(its walls, slabs, roofs, columns, beams and members no feature agrees
with, and why), `bodies`, `meshes`, `oriented_boxes`, `boxes`,
`level_planes`, `grid_axes`, `grid_arcs`, `appearances`, `links` (`id`,
`file`, `found`, `component`, `elements`, `note`), `categories`,
`left_out`, `by_elevation`, `not_built`, `memory_low`, `warnings`, and
`geometry_meshes` and `geometry_triangles` (meshes of the geometry the
file keeps), `reference_bodies`, `hidden_boxes`, `curtain_walls`,
`railings`, `group_copies`, `openings_cut`, `openings_missing`,
`openings_missing_lines`, `times` (where the import's time went: the
seconds of each step it went through, by the step's name: `read`,
`reference`, `linked_models`, `levels_and_grids`, `plans`,
`kept_geometry`, `prepared_items`, `feature_batches` and of it
`feature_evaluation` (summed over the threads, so it may be more than
the batches took), `checks`, `results`, `fallbacks`, `group_copies`,
`base_features`, `properties`, `links`; `mitcad_import_rvt::TIME_STEPS`
says what each holds; `rvt.corpus` prints them, and the application logs
them with its import process's other parts, `Import times of <file>: …`),
and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and `seconds`.

### Import and export > .solidcraft import

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per
placed body; `valid` when `expected` asks for it; `appearance`, the name
of its own appearance); the appearances the file's colours made
(`appearances`: per appearance its `name`, `color` bytes, `opacity`,
`bodies` and number of `faces`); the kinds without a MitCad counterpart
with their counts; notes; and `check` with `expected`.

- Colours: the file's `appearances` of bodies (by name), faces (a point
  on the face) and components become document appearances, one per
  colour and opacity, named by the file's name of the look (SolidCraft's
  `Custom` by its colour, `Custom(204,51,51)` or
  `Custom(210,226,240,0.35)`, as SolidCraft names a colour without a
  name; a name a library or document appearance has gets ` (2)`). A body
  gets its own look, else its component's (the bodies the component owns
  itself); a face its own at the file's point (the body's face nearest
  it, within 5 % of the body's size), by MitCad's topological name. A
  body the file gives no look keeps MitCad's (the file stores no default
  colour). Physical materials (`materials`, `user_materials`) are not
  mapped. Colours of bodies that did not come in and faces not found are
  named in the report's notes. Part of the import's undo step.

## A part's import stage by stage

- `import_ipt` of a part's stored bodies (no design, or `bodies_only`)
  has `stages`: the seconds of each stage, adding up to `total`, the
  time from opening the file to the report: `read` (the file and its
  B-rep records), `converted` (the ASM data parsed and converted to the
  neutral model, `core/asm`), `history states counted`, `handed over`
  (each body's data handed to the builder), `built` (the builds; each
  body's `steps` break this down), `meshes`, `added` (the base features),
  `appearances`, `units, properties and material`, `hidden` and, with a
  `reference`, `reference compared`. `offsets` gives the offsets the
  conversion made from their definition:
  `surfaces` and `curves` made on them, `checks` (different offsets
  checked against their definition), `reused` (checks answered by the
  same offset's earlier check) and `seconds` (the checks' time, part of
  `converted`). `seconds` (`read`, `build`) is kept besides.

## A filament's colour is its appearance

- **A material's appearances.** A [material](app-and-agents.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

| Command | Fields | Result |
|---|---|---|
| [create_material, edit_material](app-and-agents.md#materials) | their entries: `appearances` | |
| [set_body_material](app-and-agents.md#materials) | its entry: `appearance_id` | |
| [set_component_material](app-and-agents.md#materials) | its entry: `appearance_id` | |
| [set_body_appearance](app-and-agents.md#appearances) | its entry | |

- **A library's material** (`print_library.rs`,
  `document/print_library.rs`, `document/library_items.rs`) keeps its
  whole list: its file carries every appearance of the list that is not
  the library's, the default's in `appearance` and the others
  in `appearances` (in the list's order; left out when there are none, so
  a material of one appearance is written with `appearance` alone).
  `save_to_print_library`,
  `create_material` and `edit_material` with a `library` carry them from
  the design (or from the item duplicated). Inserting the item into a
  design (`copy_from_print_library`, a `library` named by
  `set_body_material` or `set_component_material`,
  `update_from_print_library`, `create_material` based on it) brings the
  whole list: a carried appearance the design does not have is added; one
  the design has of the same id and look is used; one of the same id and
  another look comes under a free id (`translucent_blue_1`) in its place of
  the list, and counts as the same when a newer version is compared.
  Another of the list that is neither the library's nor carried nor the
  design's is left out. A *default* that is none of these (an item file
  without it, such as one a slicer import wrote) refuses
  only a change that names it (`appearance`): `edit_material` and
  `create_material` with a `library` (a rename, a density, print
  settings, a Duplicate of the item) and `merge_materials` go on. When
  it is the material's own color, `<id>_colour` of its id or of the one
  it was copied from (`based_on`), its `-` and `/` as `_`
  (`generic-tpu-bbl-a1m` → `generic_tpu_bbl_a1m_colour`), it is made
  again as an import makes it (the library's white plastic in the
  material's filament color: its own `filament_colour`, else a slicer's
  `default_filament_colour` it keeps, else the neutral gray `#BFBFBF`;
  named `<name> color`, an FDM plastic's look) and the file carries it
  afterwards (a design copy showing it gets it too); another id stays
  the default, carried by none, and the answer's `warnings` names it
  (`material generic-tpu: there is no appearance lost_look; kept as its
  default`). `library_items` gives a library material row's
  `carried_appearances` ([Print libraries](#print-libraries)).

A material without `appearances` offers its default alone, and one with
a `filament_colour` gets that colour as an appearance of its list; a
library file without `appearances` carries its default appearance alone.

## Appearances

```json
{"query": "appearances", "ids": ["my_red", "steel_satin"]}
```

Code: `core/model/src/document/appearances.rs` (`Document::appearances_json_of`
for `ids`). Tests: `core/model-tests/appearance`
(`appearances_ids_4367_tests.rs` for `ids`, the texture tests below).

### Appearances > Textures

- **Embedded:** `"data"` (base64 of a PNG or JPEG file, checked by its
  first bytes; at most 32 MB) embeds the image; `path` then names the
  file it came from. The `appearances` query lists an embedded texture
  with `"embedded": true` and `"image_sha256"` (the digest of the image
  file) instead of its data; that form sent back keeps the embedded image
  (`"embedded": true` without `data` keeps the image the appearance has,
  or that of `based_on` for a new one; refused when there is none), so
  the application changes a texture's size or rotation without sending
  the image again.

### Appearances > Texture map sets

- **No base colour image:** a texture may leave out `path` (and `data`)
  when one of its maps has an image; the `appearances` query and the
  design file then have no `path` (`Texture::has_base_image`). The
  rendered view draws the maps over the appearance's `base_color` (an
  occlusion map darkens it), the shaded view and the swatches show the
  base colour, the USDZ export writes the colour. A texture with no image
  at all is refused (`texture: it has no image: give the base color or
  another map an image, or remove the texture`): `"texture": null`
  removes it. So the Appearances window sets, replaces and removes each
  image of a set alone.

- **Listing:** the `appearances` query lists each embedded map image as
  the base colour's, `{"path", "embedded": true, "image_sha256"}`, and
  `source` as given. That form sent back keeps the images. `"embedded":
  true` with `image_sha256` keeps the image of that digest the design
  embeds, also another appearance's (so a set is reused without sending
  its images again; refused when the design has none of that digest);
  without `image_sha256` it keeps the image of the same map of the
  texture it replaces (or of `based_on`).

(The texture as the `appearances` query lists `wood_cherry`'s, with the
tint added: `"embedded": true` keeps `based_on`'s images.)

### Appearances > Built-in wood and panel textures

- **Listed as embedded images:** the `appearances` query lists each image
  as `"embedded": true` with its `image_sha256`, as a design's embedded
  ones, `path` `<id>-color.jpg`, `<id>-normal.jpg`, `<id>-roughness.jpg`,
  and `source` `{"id": "mitcad", "asset": "<id>", "resolution": "1k",
  "license": "MIT"}`; `appearance_image` gives the bytes.

### Appearances > Built-in metal finishes

- **Offered by the materials:** a built-in or a dataset material whose
  look is one of a metal's looks lists the metal's others in its
  `appearances` (`appearance::other_finishes`), its default unchanged.

## Materials

What bodies are made of (`core/model-leaves/src/material.rs`,
`document/materials.rs`, `api/materials.rs`). A material is an object:

| Field | Meaning |
|---|---|
| `id` | letters, digits, `_`, `-`, and `/` between parts (`<vendor>/<product>`) |
| `name` | unique among the materials the design shows |
| `density` | g/cm³ |
| `appearance`, `appearances` | the default appearance a body gets with it (an id of the [appearances](#appearances)) and the others it offers, in order ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |
| `class` | `metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other` ([Material classes](#material-classes)) |
| `filament` | values of the `Print Filament` set of the [print key map](printing.md#print-settings-key-map) by key: `filament_type`, `temperature`, `bed_temperature`, …; no `filament_colour`, which is its appearance's ([A filament's colour is its appearance](printing.md#a-filaments-colour-is-its-appearance)); the density is the material's own, not a `filament_density`. A key that names a slicer's own preset, `filament_settings_id`, holds `{"<slicer id>": "<name>", ...}`: the slicer's filament preset the material is based on, which a 3MF export writes as the filament's preset and as the preset it inherits from (in `inherits_group` for the Bambu Studio family, in PrusaSlicer's `inherits_cummulative`; an imported user preset inherits from its system preset instead, [A user preset's system preset](printing.md#a-user-presets-system-preset)); a material without one is written under its own name, inheriting from nothing (`print_files_tests`) |
| `slicer` | a slicer's filament settings the key map does not have, by slicer id: its keys as text, written back only to that slicer ([Print profiles](printing.md#print-profiles)) |
| `variants` | `[{"printer", "nozzle", "filament", "slicer"}]`: its values for other printers and nozzles, each only what differs from the material's own ([A filament's variants](printing.md#a-filaments-variants)) |
| `properties`, `reference` | mechanical and thermal values and where they came from ([Material properties](#material-properties)) |
| `sheet_process` | `metal`, `board` or `laser_sheet`: how a sheet of it is cut ([Sheet process profiles](sheet-metal.md#sheet-process-profiles)) |
| `machining` | `{"group", "numbers"}`: how it is machined ([What a material cuts like](#what-a-material-cuts-like)); left out: it has no cutting values |
| `based_on` | the material it was made from |
| `version`, `origin` | its version in its library, and `{"library", "id", "version"}`: where the design's copy came from (a library's or an import's; [Print profiles](printing.md#print-profiles)) |

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name; free among the design's and the libraries' names), `density`, `appearance`, `appearances`, `filament`, `slicer`, `variants`, `class` (stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`), `sheet_process`, `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearances it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `machining`, `properties`, `reference`, `dataset` (an entry of the [material dataset](#material-properties); not with `based_on`), `library` (`user` or `project`: made as a new item file of that library, [Items where they live](printing.md#print-profiles)), `project` | `id`; undo step `Create Material Acme PETG` (with a library item's appearances, one step). With `library`: `id`, `library`, `version` (1), `path`, the file's undo step; `version` and `origin` refused |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `appearances`, `filament` (its keys are set, a key with null removed), `slicer` (a slicer's own keys by slicer id, a key with null removed), `variants` (every variant, in the place of those it has), `variant` (one: `{"printer", "nozzle", "filament"}` sets its values, a key with null removed, and makes it when the material has none of that printer and nozzle; `{"printer", "nozzle", "remove": true}` removes it), `class`, `sheet_process` (null takes it away), `version`, `origin`, `machining`, `properties`, `reference`; `library`, `project` (that library's item: the change applied key by key on its newest version and the design's copies) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change); `dataset` is refused. With `library`: `version` (the library's new one; the old one when nothing changed), `path`, one undo step for the file and the design's copies; `version` and `origin` refused |
| `delete_material` | `id`; `library`, `project` (that library's item file) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; its hand-set purge volumes go with it ([Purge volumes](printing.md#purge-volumes)); undo step `Delete Material Acme PETG`. With `library`: `path` (removed), `kept` (the design's copies that stay, its own unsaved items from then on: those bodies or components use), `removed` (unused copies taken out); one undo step with the file |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `appearance_id` (one of the material's appearances for the component's bodies without one of their own; left out: the material's default; refused without a material), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | `{}`; undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material` (a built-in id below or one of the design's materials; with `library` that library's item; null: none of its own), `appearance` (`replace`: the material's appearance becomes the body's; `keep`: the body keeps its own; left out: replace unless the body's appearance was set by hand), or `appearance_id` (instead of `appearance`, refused together: the appearance for the body, one the material offers or one that joins its list), `library` (`base`, `user`, `project`), `project`, or `expression` (a text: a material id, else the name of one material; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Material of Body1` (material, appearance and the material's grown list together; a library's item copied in, or the design's copy of it reused, in the same step); nothing recomputed; the body must exist at the marker |

| Query | Fields | Result |
|---|---|---|
| `materials` | | the built-in materials the design does not replace, in their order, then the design's: the fields above, `built_in`, `replaces_built_in` (a design's material with a built-in's id), `class` (its own or worked out, as in `library_items`), `class_fixed` (true when print settings make it an FDM plastic), `display_color` (its appearance's), `appearances` (every one it offers, its default first; the default alone without a list, none without an appearance), `bodies` (uids of bodies that name it), `components` (whose default it is) and `component_appearances` (`{"C2": "plastic_black"}`: the components that chose one of its appearances) |
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body` (with `made_from`, the body whose material it is, when the body takes the material of the body it was made from), `component` (with `component`, whose default it is) or `default` (the built-in default's fields, steel, which stands for a density only: the body has no material; with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`); `appearance_set_by_hand`; for a material with variants `variant` (as `print_settings`' `filament` gives it, null: the base) |
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change: the new material does not offer it |

### Materials > A body's appearance and its material

- **A material's appearances:** a material keeps its default
  `appearance` and `appearances`, the others it offers in order.
  `appearances` in `create_material` and `edit_material` is every
  appearance it offers in order, in the place of its list: the default
  stays when it is among them, else the first is the default (none for an
  empty list); each must exist. `appearance` alone makes one of the list
  the default (the old default staying in the list), or replaces the
  default with another one; with `appearances` too, it is the default and
  the list keeps the others. `library_items` gives a material row's
  `appearances` too.

## Optimize Design: unused resources

- **A material's look**: a material uses no library look's set by being
  named. The set of its look (its `appearance`) is used while a body
  shows that look on at least one face: a body made of the material (its
  own, one from a component up its path, or the default material for a
  body with none) without an appearance of its own or its component's
  covering it (a body whose every face has an appearance of its own shows
  none of it). A face that keeps the look of the body it came from (Keep
  Appearances) shows it too. This applies to the built-in materials and
  the design's own alike, and is read from the evaluated design. The
  other looks a material offers (its `appearances`) are used only where
  something else names them. Two names of a material count: an own
  material that nothing names is an unused item, which uses the looks it
  lists; and while a body's material follows an expression, a text it can
  take a material from (`'brass'`, a table's cell) uses that material's
  look.

## Appearances that follow a feature's faces

- The `appearances` query lists the features of each appearance as
  `features` (when there are any); `delete_appearance` takes the links
  away and answers their features as `features`. Deleting a feature takes
  its link away; undo brings both back. Discard History, which removes
  the features, first gives the faces each link paints its appearance as
  per-face appearances, in the same undo step, so they look the same.
  Optimize Design keeps an appearance a link names.
