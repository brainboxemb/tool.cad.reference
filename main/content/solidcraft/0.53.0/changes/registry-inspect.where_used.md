{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "inspect.where_used — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-inspect.where_used.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.where_used.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chain",
  "id": "inspect.where_used",
  "label": "Where Used",
  "panel": "",
  "params": "path: the design to look for (.sc); root: a folder scanned recursively for .sc designs; max_depth?: levels of parents to follow, 1 to 256 (default 32; 1 is the designs that link `path` themselves) → parents [{path, depth, uses, cycle?}] (every design under root that links `path`, directly or through other designs, each once, nearest first), order (the same designs, children before parents, designs in or above a cycle last), scanned, truncated, unreadable, unreadable_count, warnings. Only the link information of each design is read (no geometry is opened or evaluated), inside the folders the caller may read; links are followed only to files the caller may reach, and symbolic links are not entered, nor are folders whose name starts with a dot. Only .sc (and legacy .solidcraft) designs are scanned, for their component links: a drawing's sources, plain .json designs and .scdwg drawings are not. At most 10000 designs (unreadable ones count), 20000 folders, 32 folder levels, 10000 links a design and 100000 links in all are read (truncated says a cap was reached); a relative path is read from the app's working folder",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
