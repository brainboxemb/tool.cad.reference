{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "body_material",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/body_material.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/body_material.json)

Materials

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "query": "body_material"
}
```

## Native reference text

Materials

| Query | Fields | Result |
|---|---|---|
| `body_material` | `body`, `occurrence` (the path that places it, `O1/O4` or names) | the material's fields and `source`: `body` (with `made_from`, the body whose material it is, when the body takes the material of the body it was made from), `component` (with `component`, whose default it is) or `default` (the built-in default's fields, steel, which stands for a density only: the body has no material; with `print_material`, `id` and `name` of what a slicer gets meanwhile: the print default `pla`); `appearance_set_by_hand`; for a material with variants `variant` (as `print_settings`' `filament` gives it, null: the base) |

### Physical Properties > Volume, Area and Mass of a component

A component's computed properties ([Properties](parameters.md#properties),
[Property values that refer to other
values](parameters.md#values-that-refer-to-other-values))
`Volume`, `Area` and `Mass` (set `Computed`) are totals: its own bodies
and the bodies of every occurrence below it, at any depth, each placement
counted (a component placed twice counts twice), linked components' bodies
included, hidden occurrences too (a total of the design, not of the view).
They are taken as Physical Properties (`properties`) takes them: a body
once per occurrence path, with the material it has there (`body_material`
with the path from the root), a machined occurrence by its pieces, a
linked design's display envelope by its shared body; the root's values
equal the `properties` query's `total` of the whole design. A component
placed more than once counts under its first placement (one piece; a parts
list row's quantity multiplies it); a component placed nowhere counts its
own bodies. `Area` is the sum of the counted bodies' areas. `Mass` is
there only while every counted body has a material; `Volume` and `Area`
are there whenever a body is measured. A component without sub-components
has its own bodies' values.

### Bodies > Material and appearance of new bodies

Until it gets one of its own, such a body takes the material and the
appearance of the body it was made from, each on its own and live: a copy
of a copy follows the chain back, a later change of the source changes the
copies, and nothing is written into the copies' attributes, so undo,
saving and reopening keep only what the user set. Everything that reads a
body's material or look follows it: `body_material` (its `source` is
`body`, with `made_from`: the body whose material it is), the shaded and
rendered views, the picture, the 3MF, glTF, USDZ and URDF colours, the
print settings, the masses, Center of Mass and the lists. The `bodies`
query gives such a body's `material` and `appearance` as it takes them,
with `made_from` (the body it was made from) while it takes either from
there, and also: `material_from` (the body whose material `material` is,
when the body has none of its own and takes its source's);
`default_material` and `default_material_from` (the material the body
takes once its own is cleared, `set_body_material` with no material, and
the body it comes from, when a body it was made from names one; left out
otherwise: it then takes its component's default); `appearance_from` and
`default_appearance_from` (the same of its appearance; left out: its
material's look). The Material tool reads them: a body with
`material_from` has no material of its own (the picker starts on
**Default**), and when every picked body has the same `default_material`,
the picker's **Default** entry names that material (**Default (Wood -
Oak)**), its line the body it comes from, in the place of the root's
default; the Appearance tool likewise with `appearance_from` and
`default_appearance_from`.

### Bodies > Bodies that differ from their component

The Make tab marks the Browser rows of the bodies whose material or print
settings differ from their component's. The query
`{"query": "make_differences"}` lists them:

- `material`: the name of the body's own material when it is not the one
  its components give it in one of its placements (the nearest component's
  default up the occurrence path, else the root's, else the built-in
  default, as `body_material` takes it); null when it has none of its own
  or the same.

## CAM: the stock is a material of the design

| Value | The stock is |
|---|---|
| `{"from": "body"}` | the Stock Body's material when the stock is a body that has one, else the one material of the bodies the setup machines, each as the `body_material` query resolves it. It follows them. A new setup starts with it |
| `{"material": "<id>"}` | a material of the design or a built-in one, picked by hand |
| `null` | not given: the operations take their tools' plain speeds |

`cam_setups` gives the choice as `stock_material` (left out when not given)
and what it means now as `stock_material_now`, null when not given:

| Field | Meaning |
|---|---|
| `from` | `body` or `picked` |
| `id`, `name`, `appearance` | the material |
| `group`, `cuts_like` | its cutting group's word and name; null when it has none |
| `own_numbers` | it has cutting numbers of its own |
| `source`, `owner` | From Body: whose it is (`stock_body`, `body`, `component`, `design`), and that one's name |
| `missing` | why there is no material: `no_material`, `several`, `gone` |
| `body_material` | `{id, name}` of the bodies', beside one picked by hand |
| `warning`, `help` | what to see to, in words, and what helps: `choose` a material, `from_body`, `set_values` (its cutting values) |

### Print profiles > Export to a slicer

**No material, no printer.** A body without a material of
its own or of a component up its path prints as the print default, the
built-in `pla` (`PLA Plastic`, the material print analysis assumes), in
its own appearance where it has one, else PLA's: not as the design's
default steel, which only stands for its density. `body_material` of
such a body (`source` `default`) gives that print default as
`print_material` (`id`, `name`). With nothing chosen at all (no material,
printer, process or value) the export is geometry only and writes no
project settings. A
print project without a printer (no profile chosen and no slicer's
preset name kept) names a stand-in printer,
`Mitcad printer`, which the slicer does not know and slices nothing
with until a real printer is chosen there; the Bambu family's and
PrusaSlicer's exports then warn `no printer profile was imported: …;
import the printer's profile first (import_print_profile, or the
Printer row of Send to Slicer)`. That warning is the agents' text; the
result then also has `warning_messages`, every warning as the
application shows it, this one in plain words without the command
(`docs/ui-conventions.md`, "What a message says"). A Bambu-family
warning about the slicer's keys (keys that the bodies' processes keep
otherwise, which PrusaSlicer's export warns of too, keys kept by the materials
of only some slots, values per nozzle variant, values the project cannot
carry or of a type the loader does not read, the printer's lists per
extruder or per nozzle variant that disagree, one nozzle diameter for
several extruders) names its keys in `warnings` for agents
(`filament_dev_ams_drying_temperature, …: kept by the materials of only
some filament slots; …`, at most eight named, then `and <n> more`); its
`warning_messages` entry is the sentence without them, and the result
then also has `warning_keys`, beside `warning_messages` and of its
length: each warning's keys, all of them (`[]` for one about none). The
application shows them by the key table's plain names and counts the
rest, never a raw key (`print_files::KeyedWarning`).

## A filament's variants

The material commands take the variants:

| With variants | Fields | Result |
|---|---|---|
| `body_material` | as in [Materials](app-and-agents.md#materials) | also `variant` (as `print_settings`', null: the base) for a material with variants |

## Bodies that differ from their component

| Query | Fields | Result |
|---|---|---|
| `make_differences` | | the bodies that differ, each `{body, name, material, print}`: `material` the name of the body's own material when it is not the one its components give it in one of its placements (the nearest component's default up the occurrence path, else the root's, else the built-in default, as `body_material` takes it), null when it has none of its own or the same; `print` what the body itself sets of its print settings, in its property sets' order: a printer or process value by its plain name (`Walls`), a profile choice as `Printer profile` or `Process profile`, a slicer's own key with the slicer's name (`Print Filament` is the material's and is not listed). A body with neither is left out; a design without such bodies gives `[]` |

### Materials > A body's appearance and its material

- **Set by hand:** a body's appearance is set by hand when it has one and
  the material it is made of does not offer it. The `bodies` and
  `body_material` queries mark such a body `appearance_set_by_hand`; the
  application asks before replacing one (`material_conflicts`). A
  component's default material does not change its bodies' appearances.

### Materials > Material targets

- Each of `bodies`: `uid`, `name`, `component`, `visible`, `material`
  (what it is made of as the `body_material` query finds it, null when
  nothing names one: never the built-in default), `material_name`,
  `source` (`body`, `component` or `default`, as `body_material`'s),
  `own` (its own assignment, null without), `expression` (its material
  binding, null without). A body a linked design makes (a component
  linked from a file, or a component of such a design linked with its
  components; not a library part) has `linked` (that linked component),
  `given` and `given_name` (the material the design gives it when the
  link was last read, null for none) and `override` (a material set on
  it here, or a binding, that differs from what the design gives: kept by
  Update Link).

## Material and process notes

Its `label` is `{"text": …, "lines": […]}`, worked out whenever the
annotations are asked for, so that it follows the design:

- A material note: the name of the material the body is made of, as
  `body_material` gives it (its own, else its component's default along
  the pick's `occurrence`, else the root's): `["PLA"]`.

## What a material cuts like

`materials`, `body_material`, `library_items` and `material_dataset` give
`machining`; the first two also `cuts_like`, the group's name ("Aluminum
6061"). Library copies and updates, the [files of
materials](../../../../docs/material-files.md) and the comparison of versions
(by the group's name) have it. The design file writes it with the material
only when it says something.
