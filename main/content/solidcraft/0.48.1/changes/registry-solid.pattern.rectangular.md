{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "solid.pattern.rectangular — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-solid.pattern.rectangular.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/solid.pattern.rectangular.md)

[Current command](../commands/solid.pattern.rectangular.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"features: [names] | bodies: [names] | components: [names]; dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip)"
```

**0.48.1**

```json
"features: [names] | bodies: [names] | components: [names]; dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; distance1?, distance2?: count_spacing|count_extent|spacing_extent (what sets each direction; default count_spacing; count_extent: count<k> and extent<k>, the distance from the first copy to the last, spacing = extent / (count - 1); spacing_extent: spacing<k> and extent<k>, as many copies as fit, none past the extent's end); extent1?, extent2?: expr (greater than zero); copy_at_end1?, copy_at_end2?: bool (spacing_extent: one more copy exactly at the extent's end when the spacing doesn't divide it, so only the last gap is shorter); alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip)"
```

Native metadata comparison only; runtime compatibility is not verified.
