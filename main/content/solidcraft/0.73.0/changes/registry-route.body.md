{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "route.body — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-route.body.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.body.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"route: id|name (a route with its od); name?, body_name? → the Cable feature: the route's cable swept where the parts are placed, rebuilt as joints move them. A route with lengths lays the shape route.check solves; one without, its anchors with their rounded corners. Top assembly only"
```

**0.73.0**

```json
"route: id|name (a route with its od, or a ribbon section); name?, body_name? → the Cable feature: the route's cable swept where the parts are placed, rebuilt as joints move them. A route with lengths lays the shape route.check solves; one without, its anchors with their rounded corners; corner_radius? (mm, a route without lengths) also rounds every corner it leaves sharp, for the body only, smaller where that does not fit (named in the warning). A ribbon sweeps its rectangle, its face turned as its anchors hold it. Top assembly only"
```

Native metadata comparison only; runtime compatibility is not verified.
