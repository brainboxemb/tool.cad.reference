{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "design_instructions",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/design_instructions.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/design_instructions.json)

Project and Design Instructions

## Native reference text

Project and Design Instructions

| Query | Fields | Result |
|---|---|---|
| `design_instructions` | | `text`, `empty`, `characters`. Through MCP: the scope's status as `agent_instructions` gives it (below), the text only when approved |

### Project and Design Instructions > AI assistant content: what an assistant may read

Instructions, comments, replies, resolutions and comment images are text
and pictures from whoever wrote the design or the project, and may hold
indirect prompt injections. MitCad discloses none of it to an assistant
(external MCP clients, the integrated chat, the headless server) until
the user approved that exact content on this computer
(`core/mcp/src/agent_content.rs`):

- **Checked at delivery**: `mitcad://comments`, the `comments`,
  `design_instructions` and `agent_instructions` queries,
  `comment_attachment` (by id), `mitcad://project/instructions`, the
  chat's attached comments and every subscriber notification follow the
  approvals as they are when the answer is sent, so an answer asked
  before a revocation is withheld when it arrives.
