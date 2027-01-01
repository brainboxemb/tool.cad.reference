{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "point_cloud_alignment",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/point_cloud_alignment.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/point_cloud_alignment.json)

Point clouds \> Align a point cloud

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "faces": [
    "F2:end(r{c1})"
  ],
  "name": "PointCloud1",
  "query": "point_cloud_alignment",
  "start": "shape"
}
```

## Native reference text

Point clouds > Align a point cloud

| Query | Fields | Result |
|---|---|---|
| `point_cloud_alignment` | as `align_point_cloud` | the same; the cloud stays where it is |
