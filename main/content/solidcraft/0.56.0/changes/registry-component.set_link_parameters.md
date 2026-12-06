{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "component.set_link_parameters — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-component.set_link_parameters.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/component.set_link_parameters.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "update",
  "id": "component.set_link_parameters",
  "label": "Set Link Parameters",
  "panel": "",
  "params": "component: id or name of a component linked to a design; parameters: the design's parameter names to expressions ({\"length\": \"800 mm\"}; null or {} clears them); merge?: bool (default false: the given parameters replace the link's; true: change only these) → component, parameters, updated. Replaces the link's parameters and builds the part again with them on top of its configuration row, as one undo step; a value outside the limits the design declares (a parameter_range or allowed-values configuration rule) is refused naming the rule and nothing changes",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
