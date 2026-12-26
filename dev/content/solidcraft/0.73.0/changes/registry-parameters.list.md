{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-parameters.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.list.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"favorites?: bool (only favourites), filter?: all|user|sketch|driven|feature|model|favorites → parameters (name, expression, unit, value (mm/deg in every reply), display_value (in its own unit), source, feature/input, comment, favorite, uses, used_by, read_only, error) and cycles"
```

**0.73.0**

```json
"include_user_groups?: bool, favorites?: bool (only favourites), filter?: all|user|sketch|driven|feature|model|favorites → parameters (name, expression, unit, value (mm/deg in every reply), display_value (in its own unit), source, feature/input, comment, favorite, uses, used_by, read_only, error) and cycles"
```

Native metadata comparison only; runtime compatibility is not verified.
