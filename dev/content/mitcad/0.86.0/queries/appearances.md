{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "appearances",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/appearances.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/appearances.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `appearances` | | the library's and the document's appearances with their parameters ([Appearances](#appearances)) |

### Commands > Appearances

- The `appearances` query lists the library's appearances in the
  application's order, then the document's: `id`, `name`, the
  parameters, `library` (true for the built-in ones), `display_color`
  (sRGB: the colour of the shaded view and exports; the base colour,
  times the texture's `tint` in linear light where it has one,
  mitcad#3712),
  `class` (its own, a library appearance's by its id, else `other`;
  mitcad#1102),
  `bodies` (the uids of bodies that use it, also those not at the marker)
  and `faces` (`{"body", "face"}` of faces that use it).

### Commands > Textures

- `"data"` in a `create_appearance` or `edit_appearance` texture embeds the
  image: base64 of a PNG or JPEG file (checked by its first bytes; at most
  32 MB). `path` then names the file it came from. The `appearances` query
  lists an embedded texture with `"embedded": true` and `"image_sha256"`
  (the digest of the image file) instead of its data; that form sent back
  keeps the embedded image (`"embedded": true` without `data` keeps the
  image the appearance has, or that of `based_on` for a new one; refused
  when there is none), so the application changes a texture's size or
  rotation without sending the image again. A texture without `data` and
  `embedded` reads its file again.

### Commands > Texture map sets

The base colour image's colour can be tinted (mitcad#3712): the
texture's `"tint"`, sRGB `[r, g, b]` each 0 to 1 (default white, the
image as it is), multiplies the image's colour in linear light, as glTF's
`baseColorFactor` multiplies its `baseColorTexture`. So one grain set
gives every wood: Cherry's images tinted dark brown are a walnut.
`create_appearance` and `edit_appearance` set it as a field of the
texture (the `appearances` query's texture sent back with it keeps the
images); `based_on` and the listed texture sent back keep it; a white
tint is not kept. The appearance's `base_color` keeps its meaning (the
colour without the image; it does not tint the image), and its
`display_color` (the shaded view without textures, exports, drawings) is
the base colour times the tint in linear light. The rendered view, the
shaded view, the web and glTF exports (as `baseColorFactor`) and the
USDZ export (as the texture's `scale`) apply it. A component outside 0
to 1 is refused (`texture: tint: color components must be between 0 and
1, got [0.5, 1.5, 0.5]`). The design file keeps it, and the comparison
of versions shows it; versions before it refuse `tint`.

(The texture as the `appearances` query lists `wood_cherry`'s, with the
tint added: `"embedded": true` keeps `based_on`'s images.)

- **Listing:** the `appearances` query lists each embedded map image as
  the base colour's, `{"path", "embedded": true, "image_sha256"}`, and
  `source` as given. That form sent back keeps the images. `"embedded":
  true` with `image_sha256` keeps the image of that digest the design
  embeds, also another appearance's (so a set is reused without sending
  its images again; refused when the design has none of that digest);
  without `image_sha256` it keeps the image of the same map of the
  texture it replaces (or of `based_on`).

### Commands > Built-in wood and panel textures

- **Listed as embedded images:** the `appearances` query lists each image
  as `"embedded": true` with its `image_sha256`, as a design's embedded
  ones, `path` `<id>-color.jpg`, `<id>-normal.jpg`, `<id>-roughness.jpg`,
  and `source` `{"id": "mitcad", "asset": "<id>", "resolution": "1k",
  "license": "MIT"}`; `appearance_image` gives the bytes. The query lists
  no image data for any appearance (the images are megabytes, and the
  application asks often).

### Import and export > .f3d import with the timeline

The result: `file`, `design`, `items` (timeline items), `counts` (items
per outcome: `parametric`, `partial`, `fallback`, `skipped`) and
`report`: per design `parameters` (imported, as values, renamed,
skipped, mismatched), `items` (`index`, `name`, `type`, `outcome`,
`features`, `verified`, `note` (the agents' text, with the sketch's ids)
and `note_message` (the same in plain words, which the import report
shows; mitcad#1741), `component` when not the root,
`geometric_deviation`: the largest distance in mm beyond 0.001 mm at
which a lookup of its decoded inputs took the replay's geometry for the
file's, when one did; `exact_retry` when it was tried again on the
file's stored state before it: `state`, `bodies` (`keep` or `replace`),
the replayed bodies `kept` and `replaced` and whether it `matched`
there, mitcad#283), `retry_question` (`item`, `answer`: where the
import asked about those bodies, and the answer), `geometric_tolerance`
(the option used),
`history` (`states`, `built`, `matched`, `reached_end`), `bodies` (each
of the file's stored solids with `file_volume`, the replayed body it
matched, `volume_difference`, `max_deviation`, `relative_difference`;
the last is missing when the boolean differences did not finish in
time, were left out because every sample lay within 0.01 mm, or gave
more than the deviations allow; `file_faces` and `mitcad_faces`, the
faces of both, mitcad#1175),
`extra_bodies`, `warnings` (among them one that names the final bodies
that are not those stored in the file: a stored body the replay has none
for, a volume more than 1e-6 relative or a number of faces other than
the file's, a replayed body the file does not store, mitcad#1175),
`components` (`components` made,
`occurrences` placed, `external` occurrences of other documents placed
as occurrences of empty components, `linked` those of them filled from their
documents' files, `placed_inside` the captured positions inside them
that placed copied occurrences, `items` per component), `joints`
(`joints` that came in as joints, their `fixed_sides` and
`inserted_sides` (on components of other documents), joints
`kept_as_built`, `as_built` joints, joint `origins`, `grounded`
occurrences, captured `positions`, `skipped` items, `ungrounded`: unground
items, mitcad#2706), `references` (the
documents the design refers to, below), `appearances` (below), `stopped`
when the import was stopped, `low_memory` when it ran low on memory, and
`upright` for a design modelled with another up direction (below).

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden, mitcad#1175;
left out when none),
`appearances` (each made: `id`, `name`, `asset`, `schema`, `preset`,
`base_color`, `notes` on what MitCad's parameters do not hold —
translucency, emission, bump maps — and `texture`: the image the colour
comes from with its `size` and `offset` in mm and `rotation`, which the
file does not hold, and `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`, mitcad#313,
which it does not hold either, so no texture set is made from them), `physical_materials` (`asset`, `preset`, `name`,
`category`, `classification`, `density` kg/m³, `mitcad`, `bodies`) and
`gaps` (what did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`. Left out when the file has none.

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

### Import and export > .rvt import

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
`openings_missing_lines`, and `elements`: a line
per element (`id`, `link`, `global_id`, `kind`, `category`, `name`,
`level`, `outcome` (`features`, `mesh`, `reference body`, `box`,
`parts`, `not built`), `features`, `bodies`, `volume`, `checked_against`,
`reference_volume`, `volume_difference`, `box_difference`, `hidden`,
`notes`)), `warnings` and
`seconds`.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

## Materials

| Command | Fields | Result |
|---|---|---|
| `create_material` | `id` (the next free `custom<n>` when left out), `name` (`Material 1`, `Material 2`, ... when left out, never `New …`, mitcad#828; a copy `<its source's name> (copy)`, `(copy 2)`, ..., a copy of a copy counted on from its source's name, mitcad#655, mitcad#828; free among the design's and the libraries' names), `density`, `appearance`, `filament`, `class` (`metal`, `plastic`, `fdm_plastic`, `resin`, `wood` or `other`, mitcad#655, mitcad#1102, mitcad#1552: stored on the material, but `plastic` for `fdm_plastic` when the material has print settings, which make it an FDM plastic anyway; left out, a copy keeps its source's class and a new one is stored as worked out, see `library_items`; a new `wood` one without `appearance` or `appearances` gets the class's look, `wood_oak`, mitcad#1552), `based_on` (a material whose fields it starts from, by id, or a library's item `{library, id}`: Duplicate, with the appearance it carries; 1 g/cm³ and nothing else without it), `version`, `origin`, `project`, `properties`, `reference` and `dataset` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `id`; undo step `Create Material Acme PETG` (with a library item's appearance, one step) |
| `edit_material` | `id`, and the fields that change: `name`, `density`, `appearance` (null: none), `filament` (its keys are set, a key with null removed), `class`, `version`, `origin`, `properties`, `reference` ([Material properties](#material-properties)); with `library` see *Items where they live* ([Print profiles](#print-profiles)) | undo step `Edit Material Acme PETG` unless nothing changes; a built-in one is refused (`create_material` with `based_on`, or with its id, makes one the design can change) |
| `delete_material` | `id`; with `library` see *Items where they live* ([Print profiles](#print-profiles)) | `bodies` and `components` that named it: they use the built-in of the same id when the deleted one took its place, else none of their own; undo step `Delete Material Acme PETG` |
| `set_component_material` | `component` (uid, `C0` the root, or name), `material` (an id, or null: none of its own), `library` (`base`, `user`, `project`: `material` is that library's item), `project` | undo step `Set Default Material of Arm` unless nothing changes; a library's item is copied in first (or the design's copy of it reused) in the same step |
| `set_body_material` | `uid`, `material`, `appearance`, `library`, `project` | as `set_component_material` with a library; see [Visibility and display](commands.md#visibility-and-display) |

## A filament's colour is its appearance

- **A material's appearances.** A [material](commands-2.md#materials) keeps its
  default `appearance` and `appearances`: the others it offers, in their
  order (PLA Basic: Bright Green, then Black, White, Translucent Blue).
  The `materials` query gives each material's `appearances`: every one it
  offers, its default first (the default alone without a list, none
  without an appearance). `create_material` and `edit_material` take
  `appearances`, every appearance it offers in order, in the place of its
  list: the default stays when it is among them, else the first is the
  default (none for an empty list); each must exist. `appearance` alone
  makes one of the list the default (the old default staying in the
  list), or replaces the default with another one as before; with
  `appearances` too, it is the default and the list keeps the others.
  `library_items` gives a material row's `appearances` too.

| Command | Fields | Result |
|---|---|---|
| `create_material`, `edit_material` | as in [Materials](commands-2.md#materials), and `appearances` (every appearance it offers, in order) | as there |
| `set_body_material` | as in [Visibility and display](commands.md#visibility-and-display), and `appearance_id` | `{}`; one undo step `Set Material of Body1` (with the material's list when it grows) |
| `set_component_material` | as in [Materials](commands-2.md#materials), and `appearance_id` | `{}`; one undo step `Set Default Material of Arm` |
| `set_body_appearance` | as in [Appearances](commands.md#appearances) | `{}`; one undo step `Set Appearance of Body1`, with the material's list when the appearance joins it |

- **A library's material** (mitcad#1067; `print_library.rs`,
  `document/print_library.rs`, `document/library_items.rs`) keeps its
  whole list: its file carries every appearance of the list that is not
  the library's, the default's in `appearance` as before and the others
  in `appearances` (in the list's order; left out when there are none, so
  a material of one appearance is written as before). `save_to_print_library`,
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
  design's is left out. A *default* that is none of these (mitcad#1242:
  a slicer import or an older version wrote the item without it) refuses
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
  from then on (a design copy showing it gets it too); another id stays
  the default, carried by none, and the answer's `warnings` names it
  (`material generic-tpu: there is no appearance lost_look; kept as its
  default`). `library_items` gives a library material row's
  `carried_appearances` (`id`, `name`, `base_color`, `display_color`), so
  that its appearances are named and coloured before the design has them.

Designs and library files from before load unchanged: a material without
`appearances` offers its default alone, and one with a `filament_colour`
gets that colour as an appearance of its list; a library file without
`appearances` carries its default appearance alone.
