{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "print_keys",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/print_keys.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/print_keys.json)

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
| `print_keys` | `set` (`printer`, `process` or `filament`; all when left out) | `keys` in display order: `key`, `set`, `name`, `kind` (`boolean`, `integer`, `number`, `percent`, `number_or_percent`, `text`, `color`, `choice`, `points`), `unit`, `category`, `group` (ids), `advanced`, `of` (a percentage's basis), `choices` (`{value, name}`), `per_dialect` (the value names a slicer's own preset: one per slicer), for a number (`integer`, `number`, `percent`, `number_or_percent`) `min` and `max` (the widest range the key's slicers take, in its unit, a `number_or_percent` key's for its numbers; each left out where there is no bound: an angle of a direction or a compensation has neither, a length only `min` 0), `dialects`: `{dialect, key, list}` (`list`: one value per filament or extruder), with that dialect's own `min` and `max` where it takes less (Bambu Studio's -1 for "automatic" is out of OrcaSlicer's range of Tree support walls, `min` 0 and `max` 2), for a `number_or_percent` key also `percent` (whether that dialect takes a percentage, a form of its own or the same as MitCad's; Bambu Studio's line widths do not); `layout`: per set asked for, `{set, categories}`, each category `{id, title, groups}` and each group `{id, title}`, in display order |
