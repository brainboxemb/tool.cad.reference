{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "joint_dof",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/joint_dof.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/joint_dof.json)

Joints \> Joint commands and queries

## Upstream example (not replay-verified)

```json
{
  "occurrence": "O1",
  "query": "joint_dof"
}
```

## Native reference text

Joints > Joint commands and queries

| Query | Fields | Result |
|---|---|---|
| `joint_dof` | `occurrence` (uid, name or path) | in its parent component: `occurrence`, `name`, `component`, `grounded`, `group` (the occurrences moving with it), `dof`, `mobile`, `motions` (none when grounded, all six without joints, its joint's with one, null with more), `joints` (`uid`, `name`, `kind`, `other` (the other side's path name, the component's name for its own geometry), `motions`), `held` (why a part BUILD placed does not drag, in words; null otherwise). Refused in words where the timeline marker is before the pattern that places the occurrence, or that pattern has no result, and where the component's joints cannot be analysed |

### BUILD: profile assemblies > Drags and travel limits

- The `joints` query's degrees-of-freedom units and `joint_dof` carry the
  refusal as `held` (the application's drag hint shows it before a drag
  starts).
