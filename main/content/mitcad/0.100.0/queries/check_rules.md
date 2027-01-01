{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "check_rules",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/check_rules.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/check_rules.json)

Configurations: options, rows and rules \> Commands and queries

## Upstream example (not replay-verified)

```json
{
  "limit": 1000,
  "query": "check_rules"
}
```

## Native reference text

Configurations: options, rows and rules > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `check_rules` | `limit` (optional, default 100000) | the report below |

### Configurations: options, rows and rules > Commands and queries

**Check Rules** (`check_rules`) goes through every combination of the
options' finite domains (lists, and ranges with a step, a minimum and a
maximum) up to `limit` combinations; above it, it samples `limit` of them
evenly and says so. The report: `combinations` (how many there are, or
null when a domain is not finite), `checked`, `sampled`, `never_allowed`
([{`option`, `text`}]: values the cascade never keeps), `never_applies`
(rules whose `when` never holds), `empty` ([{`option`, `rules`,
`values`}]: combinations of earlier options that leave an option no
value), `rows` ([{`row`, `rule`, `message`}]: rows that break a rule),
`unrepairable` ([{`values`, `rule`, `message`}], at most 20: combinations
the cascade cannot repair), `problems` and `lines` (the report in words).

### Component libraries > Configuration tables

A design's table of sizes and options (`configurations` in the design
file, left out when empty) is described in
[Configurations](parameters.md#configurations-options-rows-and-rules):
its options, open and closed tables, rows, rules, the cascade, the
`configure` command and query and `check_rules`. A library's design is
inserted in one of its rows (`config` below). A design file whose table
has `selectors` opens as a closed table whose options are text parameters
made from the selectors.
