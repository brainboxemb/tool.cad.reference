{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "material_conflicts",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/material_conflicts.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/material_conflicts.json)

Materials

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "material": null,
  "query": "material_conflicts"
}
```

## Native reference text

Materials

| Query | Fields | Result |
|---|---|---|
| `material_conflicts` | `bodies`, `material` (null: their components' default) | `bodies`: `{uid, name, appearance}` of those whose appearance was set by hand and would change: the new material does not offer it |

## A filament's colour is its appearance

- **A body's appearance.** A body has a material and one of its
  appearances: `set_body_material` takes `appearance_id`, the appearance
  for the body (Material ▸ PLA Basic ▸ Black), in the place of
  `appearance` (`replace` or `keep`, refused together). Without it,
  `replace` (and the default unless the body's appearance was set by
  hand) keeps the body's appearance when the new material offers it, else
  gives the material's default. An appearance is set by hand when the
  material the body is made of does not offer it; `material_conflicts`
  lists the bodies whose appearance was set by hand and the new material
  does not offer.

### Materials > A body's appearance and its material

- **Set by hand:** a body's appearance is set by hand when it has one and
  the material it is made of does not offer it. The `bodies` and
  `body_material` queries mark such a body `appearance_set_by_hand`; the
  application asks before replacing one (`material_conflicts`). A
  component's default material does not change its bodies' appearances.
