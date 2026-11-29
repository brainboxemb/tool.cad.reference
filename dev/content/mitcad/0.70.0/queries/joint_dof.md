{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "joint_dof",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/joint_dof.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/joint_dof.json)

Joints \> Commands and queries

## Native reference text

Joints > Commands and queries

| Query | Fields | Result |
|---|---|---|
| `joint_dof` | `occurrence` (uid, name or path) | in its parent component: `occurrence`, `name`, `component`, `grounded`, `group` (the occurrences moving with it), `dof`, `mobile`, `motions` (none when grounded, all six without joints, its joint's with one, null with more), `joints` (`uid`, `name`, `kind`, `other`, `motions`) |

## BUILD: drags and travel limits

- The `joints` query's degrees-of-freedom units and `joint_dof` carry the
  refusal as `held` (the application's drag hint shows it before a drag
  starts).
