{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "study_values",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/study_values.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/study_values.json)

Motion studies and contact sets \> Motion study and contact set commands and queries

## Upstream example (not replay-verified)

```json
{
  "query": "study_values",
  "step": 50,
  "study": "Study1"
}
```

## Native reference text

Motion studies and contact sets > Motion study and contact set commands and queries

| Query | Fields | Result |
|---|---|---|
| `study_values` | `study`, `step` (finite) | `study`, `step`, `values` per joint uid and motion at the step; `flexible` per occurrence uid, joint uid and motion |

## Motion study keys for a flexible occurrence

- The design file keeps it as the key's `occurrence` (left out without
  one). `add_motion_study`, `edit_motion_study`, `set_study_key` and
  `remove_study_key` take it (`set_study_key` without a `value` keys
  where the joint is for the occurrence); `motion_studies` gives it with
  `occurrence_name`, `study_values` and `play_study` give the values of
  such keys under `flexible` (per occurrence uid, joint uid and motion).
