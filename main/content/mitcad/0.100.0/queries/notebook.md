{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "notebook",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/notebook.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/notebook.json)

Notebook

## Upstream example (not replay-verified)

```json
{
  "query": "notebook"
}
```

## Native reference text

Notebook

| Query | Fields | Result |
|---|---|---|
| `notebook` | `component` (optional) | `pages` (each with `id`, `name`, `component`, `folder`, its `open`, `to_check` and `done` to-dos and its `pin`; `todos_page` for the To-dos page), `folders`, `places` (the Named Places, each with the `target` behind the name), `files` (`id`, `name`, `bytes`, `picture`, `program`), `todos` (the `page` and `line` of each), `component_todos`, `hidden_pins` |

## Notebook

**The file.** `notebook` holds `pages` (with `links` and `pin`), `folders`,
`places`, `files`, `hidden_pins`, `component_todos`, the `annotations`'
numbers and the next numbers. It is left out while it says no more than the
comments do, so a design from before the Notebook is written as it was. The
comments keep each to-do's text and state too: a version that does not know
pages shows them as comments.

### Project and Design Instructions > AI assistant content: what an assistant may read

Instructions, comments, replies, resolutions, comment images and the
Notebook's pages and files are text and pictures from whoever wrote the design or the project, and may hold
indirect prompt injections. MitCad discloses none of it to an assistant
(external MCP clients, the integrated chat, the headless server) until
the user approved that exact content on this computer
(`core/mcp/src/agent_content.rs`):

- **Checked at delivery**: `mitcad://comments`, the `comments`,
  `design_instructions` and `agent_instructions` queries,
  `comment_attachment` (by id), `notebook`, `notebook_page`,
  `notebook_pieces`, `notebook_search`, `notebook_file`, the pages on a
  `drawing`, `mitcad://project/instructions`, the
  chat's attached comments and every subscriber notification follow the
  approvals as they are when the answer is sent, so an answer asked
  before a revocation is withheld when it arrives.
