{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "plugin.install — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-plugin.install.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/plugin.install.md)

[Current command](../commands/plugin.install.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"path?: plugin .zip, url?: owner/repo[@ref], or an HTTPS repository or release URL on github.com (exactly one of path/url); URL installs require both hashes from a reviewed dry run; repository?: GitHub owner/repo to preserve for an update installed from a local path; approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], fuel?: exactly the manifest's limits.fuel, at most 10000000000000, memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code"
```

**0.56.0**

```json
"path?: plugin .zip, url?: owner/repo[@ref], or an HTTPS repository or release URL on github.com (exactly one of path/url; the Mac App Store build refuses url with unsupported_capability install_from_url); URL installs require both hashes from a reviewed dry run; repository?: GitHub owner/repo to preserve for an update installed from a local path; approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], fuel?: exactly the manifest's limits.fuel, at most 10000000000000, memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code"
```

Native metadata comparison only; runtime compatibility is not verified.
