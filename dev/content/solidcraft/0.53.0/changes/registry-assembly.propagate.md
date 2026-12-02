{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "assembly.propagate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-assembly.propagate.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/assembly.propagate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "assembly.propagate",
  "label": "Propagate Changes",
  "panel": "",
  "params": "path: the design that changed (.sc); root: a folder scanned recursively for the designs above it (see inspect.where_used); dry_run?: bool (default true: evaluate each update in memory, report what it would do and write nothing); max_depth?: levels of parents, 1 to 256 (default 32) → steps [{path, depth, status, updated, unchanged, warnings, saved, error?}] in bottom-up order (children before parents, each design once), direct, transitive, saved, problems, scanned, truncated, unreadable?, unreadable_count? (designs under root whose links could not be read, so a parent may be missing; left out when none), warnings. Without dry_run each design above `path` is opened on its own, its links updated as component.update_links does (so a design is read after the designs it links were saved), and saved; the design open in this session is not replaced or changed, and is skipped (status skipped) when it is one of them, as is a design another tab or app has open or one a newer SolidCraft saved, or one with a link an importer plugin reads (its code runs only with the user's go: use component.update_links in the app). A dry run opens each design in a session of its own and shows its steps as a real run would find them (status planned, or failed or skipped with the reason; warnings carry joint conflicts and features that would fail), each design read as it is on disk. A design with a link it cannot read, or whose update makes a feature fail that did not fail before, is not saved and is named in steps (status failed); the designs that link a failed or skipped design are not updated either (status skipped, named in a warning), the others go on. A signed design loses its signature's coverage when saved (a warning says so). A cancelled run may already have saved the first designs in bottom-up order: a dry run shows what is left. The folders must be allowed for writing as well as reading",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
