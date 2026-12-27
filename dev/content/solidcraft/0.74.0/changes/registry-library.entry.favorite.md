{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "library.entry.favorite — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-library.entry.favorite.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/library.entry.favorite.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"entry: id, favorite: bool → entry, kind, favorite, look? (an appearance's, as appearance.favorite gives it); only a usable entry is starred, any star can go; at most 256 material stars; the app keeps them (a material's in library_favorites, an appearance's in render_library_favorites); no document change"
```

**0.74.0**

```json
"entry: id, favorite: bool → entry, kind, favorite, look? (an appearance's, as appearance.favorite gives it); only a usable entry is starred; any material's star can go, an appearance's while its entry can be read; at most 256 material stars and 256 Render library favorites; the app keeps them (a material's in library_favorites, an appearance's in render_library_favorites); no document change"
```

Native metadata comparison only; runtime compatibility is not verified.
