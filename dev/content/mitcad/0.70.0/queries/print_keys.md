{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "print_keys",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/print_keys.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/print_keys.json)

Print settings key map

## Native reference text

Print settings key map

| Query | Fields | Result |
|---|---|---|
| `print_keys` | `set` (`printer`, `process` or `filament`; all when left out) | `keys` in display order: `key`, `set`, `name`, `kind` (`boolean`, `integer`, `number`, `percent`, `number_or_percent`, `text`, `color`, `choice`, `points`), `unit`, `category`, `group` (ids), `advanced`, `of` (a percentage's basis), `choices` (`{value, name}`), `per_dialect` (the value names a slicer's own preset: one per slicer), for a number (`integer`, `number`, `percent`, `number_or_percent`) `min` and `max` (mitcad#746: the widest range the key's slicers take, in its unit, a `number_or_percent` key's for its numbers; each left out where there is no bound: an angle of a direction or a compensation has neither, a length only `min` 0), `dialects`: `{dialect, key, list}` (`list`: one value per filament or extruder), with that dialect's own `min` and `max` where it takes less (Bambu Studio's -1 for "automatic" is out of OrcaSlicer's range of Tree support walls, `min` 0 and `max` 2), for a `number_or_percent` key also `percent` (mitcad#655: whether that dialect takes a percentage, a form of its own or the same as MitCad's; Bambu Studio's line widths do not); `layout`: per set asked for, `{set, categories}`, each category `{id, title, groups}` and each group `{id, title}`, in display order |

## Slicer keys in print values

A plate's values (`edit_print_plate`'s `values`), a profile's and a
print setting's take Mitcad's keys of the print settings (mitcad#1897).
A slicer's own key for the same setting is refused with the key to
write instead, from the key map's dialect keys (`core/print-keys`): with
`values: {"wall_generator": "arachne"}` the refusal says that
`wall_generator` is the Bambu Studio, OrcaSlicer and QIDI Studio key of
`perimeter_generator` (Wall generator), with the value in Mitcad's form
where it converts (`"arachne"`). A slicer key that means different
settings in different slicers (`support_angle`: the support pattern's
angle in the Bambu Studio family, the support threshold in UltiMaker Cura)
names every candidate and picks none. A key of another set names that set.
A key that is no slicer's either is refused as before. Nothing is stored
under a slicer's key and no key is guessed: the value is written again
with the Mitcad key. The `print_keys` query (`set`: `process`, `filament`
or `printer`) lists every key with its name, kind, unit, choices, range
and each slicer's key.
