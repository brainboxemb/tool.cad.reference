{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "installed_libraries",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/installed_libraries.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/installed_libraries.json)

Component libraries \> Library parts

## Upstream example (not replay-verified)

```json
{
  "limit": 20,
  "query": "installed_libraries",
  "search": "profile 30x30"
}
```

## Native reference text

Component libraries > Library parts

| Query | Fields | Result |
|---|---|---|
| `installed_libraries` | none, or any of `search` (words: each is in the component's name, id or category or its library's name or id, in any case), `library` (id or name), `category`, `offset`, `limit` (default 50), `detail` | `libraries`: each library on this computer at its newest version, never fetched: `id`, `name`, `url`, `rev`, `label`, `license`, `access` ([Libraries for subscribers](#libraries-for-subscribers)). Without fields each has `component_count` and `categories` (`{category: number of components}`), no components. With any field, the libraries that have some of the components asked for, each with those `components` (`id`, `name`, `category`, `configurable`; with `detail` true also `options`, `published`, `rows`, `default_row`, `threads`). `total`: all the components that match; `offset`; `hint`: how to ask for more, in words |

#### Components and occurrences > Component commands and queries > Inserting with options, and through MCP

- **Class.** `insert_component` with a design file is a file IO command;
  with `library` alone (none of `path`, `base`, `copy_into_project`,
  `parts`) it is the model's own (`command_class_with`,
  `core/model-api/src/classes.rs`). MCP runs it only so: a component of a
  library installed in MitCad, read from this computer and never fetched;
  `path`, `base`, `copy_into_project` and `parts` are refused, and so is a
  library that is not installed (its refusal names the subscription that a
  [library for subscribers](linked-designs.md#libraries-for-subscribers)
  needs). The `installed_libraries` query (`search` finds a component)
  lists what it can name; the `configure` query with `library` reads the options
  before, `set_component_parameters` changes them after.

### Component libraries > Parts cut to length

A library component cut to length (its manifest's `build.length`,
`docs/libraries.md`) has its length as an option of its design's
configuration table (the parts library writes it so from 2.12.0 on). A
version without it (2.11.0 and older: a rod or profile with no table, a
timber board or steel tube with a closed table of sizes without the
length) is read with the length an option all the same, as the later
versions write it:

- `library_show` (the component's `configurations` and `options`),
  `library_configure` (its options, the `designation` with the length:
  `Spindle TR8x1.5 L=360`), the `installed_libraries` resolver, the
  model's `library_part_configure`, and an inserted component's source
  (`LibrarySourceDef::state`: its derived part, the `configure` query of
  Edit Options, `component_has_options`, the parts list's designation)
  read it this way. A design with the option, a part not cut to length
  and the design file itself are unchanged.

## The index of a library

A library may have a file `mitcad-library-index.json` beside its manifest
with what the lists read from its designs (the format:
[docs/libraries.md](../../../../docs/libraries.md#the-index)). The library
command `library_index` ([Library commands](#library-commands)) writes it:

- `library_show`, `library_search` (`part_number`), `library_configure`,
  `library_build_candidates`, the `installed_libraries` query and the
  Build parts a feature chooses by itself (Mount Component's slot nut)
  read a component's table, options, form fields, part numbers and parts'
  frames from the index of the version they read. Their answers are the
  same as without it. An entry is used only while the version's design is
  the one it was made from (by the id git gives the file); else, and in a
  version without an index or with one of a newer format, the design is
  read. `insert_component`, `update_library_parts` and `library_diff` read
  the designs.

## Libraries for subscribers

| Where the access level is told | What it says |
|---|---|
| `library_components` | the closed libraries' components only with `subscriber` true; each item's `library.access` |
| `library_info` | each version's `access`, `licence` and `can_fetch` |
| `community_library_fetch` | the version's `access`, which is recorded beside the clone in the library cache (`mitcad-access.json`) |
| `library_list`, `library_show`, `library_search`, `library_build_candidates`, `installed_libraries` ([its entry](#library-parts)) | the `access` recorded for the version on this computer |
| `link_target` | the version's level, as `component.library.access` |
| `community` | `subscriptions`: whether MitCad Cloud has such libraries now |

## Libraries for a newer MitCad

| Where | What it says |
|---|---|
| `library_list`, `library_fetch`, `installed_libraries` | both fields of each library, for the version used here (`rev`) |
| `library_show` | both, for the version shown: `rev` when given, else the one used here |
| `library_search` | both on each component; the components of a library without a version that works are listed with `needs_mitcad` |
| `library_build_candidates` | components come only from versions that work; one that would fit, of a library without such a version, is in `refused` (a connection in `refused_connections`) with the `reason` and `needs_mitcad` |
| `library_configure` | `needs_mitcad` of the version read |
| every `versions` list, `link_target`'s too | `needs_mitcad` on each version from the newest down to the first that works; the older ones are not looked at and have null |
| `library_info` | both for the library, `needs_mitcad` on its `versions`, and `offered`: the newest approved version that this MitCad can use and the account may download, "" for none (`approved` stays the newest approved of all) |
