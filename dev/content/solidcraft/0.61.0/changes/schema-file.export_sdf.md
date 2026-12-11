{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "file.export_sdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-file.export_sdf.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_sdf.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/gravity ` | See value pair 1 | See value pair 1 |
| ` /properties/kinematics/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/gravity `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "False writes `<gravity>false</gravity>` on every link, so Gazebo does not pull them down\n(File > Export SDF Model asks, and leaves gravity off unless told otherwise). Default: true,\nevery link under gravity, as before.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/kinematics/description `

**0.57.0**

```json
"Write every link and joint of the assembly (limits, dynamics) in `model.sdf`, an STL mesh\nfor each link, instead of the one link the bodies make. Refused with `bodies` and written\nwithout decals. With it `static` defaults to false. Default: false, the one link, as before."
```

**0.61.0**

```json
"Write every link and joint of the assembly (limits, dynamics) in `model.sdf`, instead of\nthe one link the bodies make, as File > Export SDF Model does: a link per placement, each\ncopy of a sub-assembly with joints of its own, one STL per component and each mesh or image\nwritten once, each decal on every link of its component. Refused with `bodies`. With it\n`static` defaults to false. Default: false, the one link, as before."
```

Native metadata comparison only; runtime compatibility is not verified.
