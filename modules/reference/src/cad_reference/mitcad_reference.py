"""Project verified Mitcad snapshots into durable reference data."""
import shutil
from cad_reference_mitcad.capture import write
from cad_reference_mitcad.snapshot import read, schema_for, validate_snapshot
from cad_reference_comparison.registry import compare


def build_backend(source, dest):
    versions = sorted((p for p in (source / "versions").iterdir() if p.is_dir()), key=lambda p: tuple(int(x) for x in p.name.split(".")))
    result = []
    previous = None
    for version in versions:
        manifest, records = validate_snapshot(version)
        target = dest / version.name
        shutil.copytree(version, target)
        shutil.copyfile(source / "LICENSE", target / "LICENSE")
        resource = read(version / "resource.json")["contents"][0]["text"]
        (target / "reference.md").write_text(resource, encoding="utf-8")
        index = {kind: sorted(rows) for kind, rows in records.items()}
        write(target / "index.json", index)
        for key, row in records["commands"].items():
            schema = schema_for(row["pages"])
            if schema is not None:
                write(target / "schemas" / f"{key}.json", schema)
        for key, row in records["tools"].items():
            write(target / "tools" / f"{key}.json", row["tool"])
        entry = {"version": version.name, "registry": False, "native_reference": True, "source": manifest}
        if previous is not None:
            old_version, old_records = previous
            delta = {kind: compare(old_records[kind], rows) for kind, rows in records.items()}
            write(target / f"native-changes-from-{old_version}.json", delta)
            entry["native_compared_to"] = old_version
            entry["native_changes"] = {kind: {k: len(diff[k]) for k in ("added", "removed", "changed")} for kind, diff in delta.items()}
        result.append(entry)
        previous = (version.name, records)
    return result
