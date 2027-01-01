{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "autoselect_profiles",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/autoselect_profiles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/autoselect_profiles.json)

Profiles \> Autoselect profile groups

## Native reference text

Profiles > Autoselect profile groups

| Query | Fields | Answer |
|---|---|---|
| `autoselect_profiles` | none | the current profile groups for Solid mode's Autoselect box: `eligible`, `sketch`, `component`, and the region keys `projected`, `drawn`, `hybrid` and `all` (below) |

### Profiles > Autoselect profile groups

```json
{"query": "autoselect_profiles"}
{"eligible": true, "sketch": "F3", "component": "C0",
 "projected": [], "drawn": ["r{c9}", "r{c11}", "r{c13}"],
 "hybrid": ["r{c1[c7,c3],c3[c1,c5],c5[c3,c7],c7[c5,c1]}"],
 "all": ["r{c1[c7,c3],c3[c1,c5],c5[c3,c7],c7[c5,c1]}", "r{c9}", "r{c11}", "r{c13}"]}
```

Only the final item of the whole history can qualify: an evaluated,
unsuppressed sketch with closed regions, no feature using the sketch and
the timeline marker at the end. A consumer of any of its profiles, curves
or points makes the whole sketch used; suppressed consumers and consumers
beyond the marker count too. The query never searches older sketches.
Otherwise it returns `eligible: false`, null `sketch` and `component`, and
empty group lists. The application controls Solid-mode visibility and maps
the component to its displayed occurrence.
