{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "comments",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/comments.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/comments.json)

Comments

## Upstream example (not replay-verified)

```json
{
  "query": "comments",
  "status": "open"
}
```

## Native reference text

Comments

| Query | Fields | Result |
|---|---|---|
| `comments` | `status` (optional: `"open"`, or a list `["open", "addressed"]`), `target` (optional: only comments on that target, compared as stored) | `comments`: each as above with `label` and `place` as its target is found now (for an orphan its last known place, `label` from what is left of the target, and `error`, why it is gone), `orphaned`, `resolution` (null until addressed) and `addressed_by` once addressed, and the images' fields (`attachments`, no bytes); `open`: the number of open comments in the design, whatever the filters; `revision`: a number that grows whenever the comments as listed change (a command, an image attached or removed, an effective edit, undo, redo, a target found elsewhere or gone) and stays while they do not, for a client to tell whether to read them again |

### Properties > Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property), `component_name` (optional: the root component's name, as `rename_component` gives it, also in place of a formula; empty: the default again) | `changed` (how many changed), `summary` and `component_name` as the query's. A component name another component has refuses the whole command. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |

| Query | Fields | Result |
|---|---|---|
| `design_properties` | | `set` (`Summary`), `summary`: `title`, `subject`, `author`, `keywords`, `comments` (empty where not set), `component_name`: `name` (the root component's; empty while it has the default name), `formula` (the one it follows, null for a name typed), `file_name` (the design's file without its extension, null while it has none), `statistics`: `created`, `last_saved`, `last_saved_by`, `last_saved_with` (null where not known), `open_seconds`, `active_seconds` (the totals up to the last save; 0 where the file has none); `session_counted`: `open_seconds`, `active_seconds` (what of the session open now those totals hold) |

### CAM: posts, machines and tool libraries > CAM: RichAuto DSP

The milling dialect `richauto_dsp` (label *RichAuto DSP*, `.cnc` files)
writes for mills and routers with RichAuto's hand controllers (A1X, B1X
and B5X), from the manufacturer's manuals (docs/cam.md,
*Post-processors*, RichAuto DSP). `cam_dialects` lists `{"id":
"richauto_dsp", "label": "RichAuto DSP", "extension": "cnc"}` after the
other milling dialects, so a milling machine's `controller`, a setup's
`dialect` and `cam_post`'s `dialect` take it:

- A notice, also with `comments` off, that the controller must be set to
  read F, S, T and G54 with AbsCntr Off; the header `G90 G17`, `G21` and
  the work offset (`G54` to `G59`); `M30` at the end; comments in
  parentheses.

## Comments

| Command | Fields | Result |
|---|---|---|
| `add_comment` | `text`, `target`, `author` (default `user`), optional `attachments` (images, below) | `id`, and `attachments` (the images' ids) when it has images; undo step `Add Comment C1` |
| `edit_comment` | `id`; `reply` (optional: the reply to edit, from 1 as the `comments` query lists them; left out: the comment itself); at least one of `text` (the new text, trimmed, not empty; left out, the text stays), `attachments` (images to attach after the ones it keeps, as `add_comment` takes them) and `remove_attachments` (images of that comment or reply to remove, `["A2"]`, each one it has, once) | `changed` (false when nothing changes: the same text, nothing removed or attached), and `attachments` (the new images' ids, the next ones of the design's sequence) when it attached any; undo step `Edit Comment C1` or `Edit Reply to C1`, none when nothing changes |
| `reply_comment` | `id`, `text`, `author`, optional `attachments` | `reply` (its number from 1), and `attachments` when it has images; undo step `Reply to C1`; the status stays |
| `retarget_comment` | `id`, `target` | `changed`; clears `orphaned` and takes the new target's place (none for a parameter or the whole design, never the old target's); undo step `Retarget C1`, none when nothing changes |
| `address_comment` | `id`, `resolution` (not empty), `author` | status `addressed` with its `resolution` and `addressed_by`; undo step `Address C1`, none when it is addressed so already. A resolved comment is refused (`C1 is resolved: reopen it first`) |
| `resolve_comment` | `id` | status `resolved` (from open or addressed); undo step `Resolve C1`, none when resolved already. An MCP client's is refused unless *Preferences › AI Assistants › Agents may mark to-dos done* is on (the MCP layer's check; the model does not know who calls) |
| `reopen_comment` | `id`, optional `text` (a reply saying why) and `author` | status `open`; undo step `Reopen C1`. An open comment without a `text` changes nothing; with one it gets the reply |
| `delete_comment` | `id` | undo step `Delete Comment C1`; its id is not given again |
| `remove_comment_attachment` | `comment`, `id` (`A2`) | the image goes from the comment or the reply it is on (the image viewer's Remove Image); undo step `Remove Image`; its id is not given again |

**Editing.** A comment or one of its replies is edited after it was
written, whoever wrote it (the user or an agent): its text changed,
single images removed and new ones attached, in one command and one undo
step. Everything is checked before anything changes: a refusal leaves the
comment as it was, makes no undo step and uses no image id. The
refusals: `C1 has no reply 3 (replies are numbered from 1)`, `a comment
needs a text`, `a reply needs a text`, `C1 has no image A2`, `reply 1 of
C1 has no image A1`, `image A2 is removed more than once`, and without
any change asked `an edit gives a new text, images to attach or images to
remove`. Replacing an image is removing it and attaching another in the
same edit. What stays: the author and the time of the comment or reply,
its target and place, its other replies, the status and the resolution
(an addressed comment stays addressed after its text changes; opening it
again is `reopen_comment`'s), and the images kept, with their ids and
bytes. MCP passes the command as given (an edit names no author), and an
effective edit grows the `comments` revision, so a subscriber of
`mitcad://comments` hears of it.

**The file.** `comments` (each with its stored fields and `place`, the
last known one; `"orphaned": true` only for an orphan; `last_name` only
with a target of the CAM) and `next_comment` where it is not one past the
largest id listed; a design without comments leaves both out. Builds without comment support handle these as
[fields of a newer MitCad](documents.md#fields-of-a-newer-mitcads-design).
An id twice, an empty text, author, resolution or reply, or fields that
are no target are refused on load, in words as the application shows it
(`a comment is damaged: its text is empty`), with the field and the ids
as the error's detail for agents and the log (`comments[1] (C2): the text
is empty`); a target that is not found loads as an orphan. A build that
does not know comments on the whole design refuses a design with one
(`design` is an unknown field of a target), as it refuses a feature type
it does not know; there is no compatibility layer. So does one that does
not know the targets of the CAM (`cam_setup`, `cam_operation`,
`cam_pattern`) with a design that has a comment on one; a design without
such a comment is written as before.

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

- **Withheld pieces** keep their id, status, target, `label` and `place`
  and say `"content": "pending"` (a resolution: `resolution` null and
  `"resolution_content": "pending"`); the `comments` answer counts them in
  `withheld`. An image not approved is refused in words.
