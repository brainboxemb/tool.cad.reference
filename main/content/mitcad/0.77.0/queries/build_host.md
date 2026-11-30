{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "build_host",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/build_host.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/build_host.json)

BUILD: profile assemblies \> Queries

## Native reference text

BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_host` | | the BUILD host (mitcad#394, *Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > Placement

**Where parts go (mitcad#394).** BUILD needs no component to be
activated first. Its commands place parts in the **BUILD host**: the
active component when its policy takes components, else the nearest
component up from it (along its first path from the root) that takes
components and can be edited, as the design policy puts a new component
beside a part (*Design policy*, mitcad#292). In a new design Component1
takes components (the general defaults, mitcad#421), so the host is
Component1, the active component, and nothing is redirected; a component
set to `part` still sends its parts up. When no component up takes
components, the active one (and the policy's refusal).
The `build_host` query names it. Every path (`at.occurrence`,
`length.bind.occurrence`) is from the host and every point and direction
(`at.point`, `at.direction`) in its coordinates; the joints and bound
lengths go into it. Bound lengths are assembly features, as joints are:
a component with the Assembly policy takes them. So no policy refusal
comes from where BUILD puts things.
