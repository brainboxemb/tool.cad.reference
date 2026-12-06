{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "body_material",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/body_material.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/body_material.json)

A filament's variants per printer and nozzle

## Native reference text

A filament's variants per printer and nozzle

| Query | Fields | Result |
|---|---|---|
| `body_material` | as in [Materials](commands-2.md#materials) | also `variant` (as `print_settings`', null: the base) for a material with variants |

Materials

| Query | Fields | Result |
|---|---|---|
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body`, `component` (with `component`, whose default it is) or `default` (with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`, mitcad#1727); `appearance_set_by_hand` |

## Material and process notes

Its `label` is `{"text": …, "lines": […]}`, worked out whenever the
annotations are asked for, so that it follows the design:

- A material note: the name of the material the body is made of, as
  `body_material` gives it (its own, else its component's default along
  the pick's `occurrence`, else the root's): `["PLA"]`.

## Bodies that differ from their component

mitcad#1049 (`core/model-api/src/body_notes.rs`): the Make tab marks the
Browser rows of the bodies whose material or print settings differ from
their component's. The query `{"query": "make_differences"}` lists them:

- `material`: the name of the body's own material when it is not the one
  its components give it in one of its placements (the nearest
  component's default up the occurrence path, else the root's, else the
  built-in default, as `body_material` takes it; mitcad#1150); null when
  it has none of its own or the same.

## New bodies take their source's material and appearance

Until it gets one of its own, such a body takes the material and the
appearance of the body it was made from, each on its own and live: a
copy of a copy follows the chain back, a later change of the source
changes the copies, and nothing is written into the copies' attributes,
so undo, saving and reopening keep only what the user set. The lookups
that follow it: `body_material` (its `source` is `body`, with
`made_from`: the body whose material it is), `body_look`,
`appearance_set_by_hand`, `Document::body_appearance` (the shaded and
rendered views, the picture, the 3MF/glTF/USDZ/URDF colours, the print
settings) and the masses, Center of Mass and lists that read
`body_material`. The `bodies` query gives such a body's `material` and
`appearance` as it takes them, with `made_from` (the body it was made
from) while it takes either from there.

## Material targets

- Each of `bodies`: `uid`, `name`, `component`, `visible`, `material`
  (what it is made of as the `body_material` query finds it, null when
  nothing names one: never the built-in default), `material_name`,
  `source` (`body`, `component` or `default`, as `body_material`'s),
  `own` (its own assignment, null without), `expression` (its material
  binding, null without). A body a linked design makes (a component
  linked from a file, or a component of such a design linked with its
  components; not a library part) has `linked` (that linked component),
  `given` and `given_name` (the material the design gives it when the
  link was last read, null for none) and `override` (a material set on it
  here, or a binding, that differs from what the design gives: kept by
  Update Link, mitcad#1921).

## Print profiles

**No material, no printer** (mitcad#1727). A body without a material of
its own or of a component up its path prints as the print default, the
built-in `pla` (`PLA Plastic`, the material print analysis assumes), in
its own appearance where it has one, else PLA's: not as the design's
default steel, which only stands for its density. `body_material` of
such a body (`source` `default`) gives that print default as
`print_material` (`id`, `name`). With nothing chosen at all (no material,
printer, process or value) the export is geometry only and writes no
project settings ([Print jobs: geometry only or a print
project](commands.md#print-jobs-geometry-only-or-a-print-project), mitcad#2008). A
print project without a printer (no profile chosen and no slicer's
preset name kept) names a stand-in printer,
`Mitcad printer`, which the slicer does not know and slices nothing
with until a real printer is chosen there; the Bambu family's and
PrusaSlicer's exports then warn `no printer profile was imported: …;
import the printer's profile first (import_print_profile, or the
Printer row of Send to Slicer)`. That warning is the agents' text; the
result then also has `warning_messages`, every warning as the
application shows it, this one in plain words without the command
(`docs/ui-conventions.md`, "What a message says").
