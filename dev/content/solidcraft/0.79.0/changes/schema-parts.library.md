{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "parts.library — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-parts.library.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.library.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/PartFamily/properties/materials/description ` | `` "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit." `` | `` "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit, or an inch socket screw." `` |
| ` /$defs/PartFamily/properties/sizes/description ` | `` "Each size with its dimensions in mm (which depend on the family), and `default_length`\nwhere the part has a length." `` | `` "Each size with its dimensions in mm (which depend on the family), `default_length`\nwhere the part has a length, and `fine_pitches` (mm) where its standard also has the size\nwith a fine pitch: `M10x1` is such a size." `` |
| ` /properties/materials/description ` | `` "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit." `` | `` "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit, or an inch socket screw." `` |
| ` /properties/sizes/description ` | `` "Each size with its dimensions in mm (which depend on the family), and `default_length`\nwhere the part has a length." `` | `` "Each size with its dimensions in mm (which depend on the family), `default_length`\nwhere the part has a length, and `fine_pitches` (mm) where its standard also has the size\nwith a fine pitch: `M10x1` is such a size." `` |

Native metadata comparison only; runtime compatibility is not verified.
