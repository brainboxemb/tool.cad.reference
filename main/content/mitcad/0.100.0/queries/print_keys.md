{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "print_keys",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/print_keys.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/print_keys.json)

Print settings key map

## Upstream example (not replay-verified)

```json
{
  "query": "print_keys",
  "set": "process"
}
```

## Native reference text

Print settings key map

| Query | Fields | Result |
|---|---|---|
| `print_keys` | `set` (`printer`, `process` or `filament`; all when left out) | `keys` in display order: `key`, `set`, `name`, `kind` (`boolean`, `integer`, `number`, `percent`, `number_or_percent`, `text`, `color`, `choice`, `points`), `unit`, `category`, `group` (ids), `advanced`, `of` (a percentage's basis), `choices` (`{value, name}`), `per_dialect` (the value names a slicer's own preset: one per slicer), for a number (`integer`, `number`, `percent`, `number_or_percent`) `min` and `max` (the widest range the key's slicers take, in its unit, a `number_or_percent` key's for its numbers; each left out where there is no bound: an angle of a direction or a compensation has neither, a length only `min` 0), `dialects`: `{dialect, key, list}` (`list`: one value per filament or extruder), with that dialect's own `min` and `max` where it takes less (Bambu Studio's -1 for "automatic" is out of OrcaSlicer's range of Tree support walls, `min` 0 and `max` 2), for a `number_or_percent` key also `percent` (whether that dialect takes a percentage, a form of its own or the same as MitCad's; Bambu Studio's line widths do not); for `fill_pattern` `full_infill`: `{density, choices, stand_in, dialects}` ([100 % infill](#100--infill-and-its-patterns)); `layout`: per set asked for, `{set, categories}`, each category `{id, title, groups}` and each group `{id, title}`, in display order |

## 100 % infill and its patterns

At 100 % the sparse infill is solid, and a slicer lays it only in a pattern
it can also lay a top surface in: `rectilinear`, `alignedrectilinear`,
`concentric`, `hilbertcurve`, `archimedeanchords` and `octagramspiral`.
With another it asks to change the pattern or refuses the print. The rule
holds for every `dialect` but `cura`. It is in one place,
`core/print-keys/src/full_infill.rs`, and `print_keys` gives it with
`fill_pattern`:

```json
"full_infill": {"density": "fill_density",
                "choices": ["rectilinear", "alignedrectilinear", "concentric",
                            "hilbertcurve", "archimedeanchords", "octagramspiral"],
                "stand_in": "rectilinear",
                "dialects": ["bambu_studio", "orcaslicer", "qidi_studio", "prusaslicer"]}
```

- **Nothing is changed by itself.** `set_property`, `edit_print_profile`
  and the rest set what they are given, and a design that has such a pair
  keeps it. (The application's fields set `stand_in` with 100 %, in one
  undo step.)

- **`set_property`** of `fill_density`, `fill_pattern` or `profile` in
  `Print Process` answers with `warnings` when bodies that take one of the
  two from that owner then print 100 % in a pattern that does not work, or
  in none that is set: one line per case, the bodies' names first. The
  slicer is the design's: the one its printer is a preset of, else Bambu
  Studio.

- **The 3MF export** with a `dialect` held to the rule, so also Send to
  Slicer, gives the same in its `warnings`, for the bodies it writes.

- An [Infill Zone](#infill-zones-infill_zones) of 100 % prints in its
  body's pattern and is warned of the same way.

```json
{"cmd": "set_property", "owner": "F1.b0", "set": "Print Process", "key": "fill_density", "value": 100}
```

```json
{"warnings": ["Body1: the sparse infill pattern Gyroid does not work at 100 % infill, and the slicer may refuse the print: choose Rectilinear or another pattern that works at 100 %, or set a lower density"]}
```
