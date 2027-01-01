{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "copy_components",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/copy_components.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/copy_components.json)

Components copied into another design \> copy\_components

## Native reference text

Components copied into another design > copy_components

| Query | Fields | Result |
| --- | --- | --- |
| `copy_components` | `occurrences` (occurrence paths, uids or names; one inside another chosen one comes with that one only) | `design` (the chosen components as a design file's text), `folder` (the folder of the design copied from; left out for one never saved), `names` (the chosen occurrences' names), `notes` (what the copy does not have, a line each; left out when there is nothing to say) |

## Components copied into another design

Paste New of components from another design: the query
`copy_components` takes them with their history, the command
`paste_components` makes independent copies of them. The visible bodies
alone: [`copy_bodies`](#copy_bodies) and [`paste_bodies`](#paste_bodies).

### Components copied into another design > copy_components

```json
{"query": "copy_components", "occurrences": ["O1"]}
```

### Components copied into another design > paste_components

| Command | Fields | Result |
| --- | --- | --- |
| `paste_components` | `copied` (the answer of `copy_components`, unchanged) | `components` (each `component`, `occurrence`, `name`), `component` (the active one), `link_messages` (the copy's `notes`, and what else was left out); undo step `Paste New Slide` or `Paste New 2 Components` |
