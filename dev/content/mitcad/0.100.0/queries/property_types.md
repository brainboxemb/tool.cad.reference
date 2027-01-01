{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "property_types",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/property_types.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/property_types.json)

Properties

## Native reference text

Properties

| Query | Fields | Result |
|---|---|---|
| `property_types` | | `standard` (the standard types' names), `types`: `name`, `base`, `values` (`value`, `text`), `unit`, `default`, `description`, `uses` |

## Properties

The design file keeps the own types as `property_types` and the stored
properties as `properties`, one entry per owner (`owner`, `sets`: `name`,
`properties`: `key`, `type`, `value`, `source` unless `user`, `imported`,
`unit`, `decimals`), only for owners the design has (a deleted
component's are left out). Copies of components, and a design placed as a
component, bring their components', occurrences' and bodies' properties
(another design's root's become the new component's) with the own types
they use. A component that `paste_new` copies as its bodies keeps them
too, each body's on the body that stands for it, and its values refer to
the same parameters.
