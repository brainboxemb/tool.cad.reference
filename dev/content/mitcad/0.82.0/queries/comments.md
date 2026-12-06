{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "comments",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/comments.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/comments.json)

Comments

## Native reference text

Comments

| Query | Fields | Result |
|---|---|---|
| `comments` | `status` (optional: `"open"`, or a list `["open", "addressed"]`), `target` (optional: only comments on that target, compared as stored) | `comments`: each as above with `label` and `place` as its target is found now (for an orphan its last known place, `label` from what is left of the target, and `error`, why it is gone), `orphaned`, `resolution` (null until addressed) and `addressed_by` once addressed, and the images' fields (`attachments`, no bytes); `open`: the number of open comments in the design, whatever the filters; `revision`: a number that grows whenever the comments as listed change (a command, an image attached or removed, undo, redo, a target found elsewhere or gone) and stays while they do not, for a client to tell whether to read them again |

## Design properties

| Command | Fields | Result |
|---|---|---|
| `set_design_summary` | `title`, `subject`, `author`, `keywords`, `comments` (each optional: a field left out keeps its value; an empty or blank text removes the property) | `changed` (how many changed), `summary` as below. One undo step, `Design Properties`; none when nothing changes. A user's text over an imported one keeps the import's value beside it (`edited` in `property_sets`) |

| Query | Fields | Result |
|---|---|---|
| `design_properties` | | `set` (`Summary`), `summary`: `title`, `subject`, `author`, `keywords`, `comments` (empty where not set), `statistics`: `created`, `last_saved`, `last_saved_by`, `last_saved_with` (null where not known) |

## Comments

**The file.** `comments` (each with its stored fields and `place`, the
last known one; `"orphaned": true` only for an orphan) and `next_comment`
where it is not one past the largest id listed; a design without comments
leaves both out, so older versions read it. Builds without comment
support handle these as [fields of a newer MitCad](#fields-of-a-newer-mitcads-design);
builds before mitcad#1132 refuse unknown top-level fields. An id twice,
an empty text, author, resolution or reply, or fields that are no target
are refused on load, in words as the application shows it (`a comment is
damaged: its text is empty`), with the field and the ids as the error's
detail for agents and the log (`comments[1] (C2): the text is empty`;
mitcad#2011); a target that is not found loads as an orphan. A build
before mitcad#2010 refuses a design with a comment on the whole design
(`design` is an unknown field of a target), as it refuses a feature type
it does not know; there is no compatibility layer.
