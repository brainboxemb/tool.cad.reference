"""One-off verification of the deployed Pages commit. Never merge this fixture."""
import hashlib
import urllib.error
import urllib.request

BASE = "https://brainboxemb.github.io/tool.cad.reference/"
PAGES_COMMIT = "25de11ce64ca5fdf04982be65ebb53cdf6594c2e"
EXPECTED = {
    "index.html": {
        "sha": "535e6e828e6a8ec38c96e0a1910f4257e78d9afd",
        "size": 14468
    },
    "BUILD_COMMIT.txt": {
        "sha": "ce0f8aa49d79324da34d1b1056f633f627777e4a",
        "size": 41
    },
    "dev/index.html": {
        "sha": "8e478369ce92ec0dfabd59d99aef52f819e0f293",
        "size": 14560
    },
    "solidcraft/0.61.0/index.html": {
        "sha": "4aa837a8f2cd9aa2b7776c879027f5b8a8497c38",
        "size": 899779
    },
    "solidcraft/0.61.0/changes.html": {
        "sha": "ec8e03728bbabd2827fddbb2870b19a7a30e74b6",
        "size": 131858
    },
    "solidcraft/0.61.0/commands/solid.box.html": {
        "sha": "bd400a23b907b43d63e6fb857445e8861ebfa6dd",
        "size": 102815
    },
    "solidcraft/0.61.0/commands/solid.box.json": {
        "sha": "8a6922d7e1e558100aafe35956b6074c3d310957",
        "size": 941
    },
    "solidcraft/0.61.0/describe/solid.box.json": {
        "sha": "cfbc3e9f5a3f6167416f395f26461ba6c5881351",
        "size": 13367
    },
    "solidcraft/0.61.0/changes-from-0.57.0.json": {
        "sha": "7c41776bb57ab4d85015abafd71bfd4e55f8b46b",
        "size": 333472
    },
    "solidcraft/0.61.0/schema-changes-from-0.57.0.json": {
        "sha": "d7585382e533e58d629eabdc86b285606eb70e0d",
        "size": 1677265
    },
    "mitcad/0.86.0/index.html": {
        "sha": "18608b00ae37ee5ad6bd0a96b7e7dbfa9f0974b0",
        "size": 145628
    },
    "mitcad/0.86.0/changes.html": {
        "sha": "24ef071da8a45d33dcb90a3faf7a26af5577e2e5",
        "size": 51198
    },
    "mitcad/0.86.0/commands/add_feature.html": {
        "sha": "8cc03b18b14ceec14571dcbe85b0a0e6331a6252",
        "size": 323091
    },
    "mitcad/0.86.0/commands/add_feature.json": {
        "sha": "807e12c084a0a0eac3019cc366b951ee5c5ad4b8",
        "size": 125376
    },
    "mitcad/0.86.0/native-changes-from-0.83.0.json": {
        "sha": "fc86322412a95b7f1dda37d71819542d46781c98",
        "size": 10317433
    },
    "mitcad/0.86.0/schemas/add_feature.json": {
        "sha": "23468b102be81daac453d30524392e2dba012850",
        "size": 7323
    },
    "dev/solidcraft/0.61.0/index.html": {
        "sha": "66c75805dba93a25f8c0597c30fb9bce2b195460",
        "size": 904983
    },
    "dev/solidcraft/0.61.0/changes.html": {
        "sha": "d92e8afafc9f5f1ac010468bb6f45043735e4269",
        "size": 134346
    },
    "dev/solidcraft/0.61.0/commands/solid.box.html": {
        "sha": "fc11b487a91c662c300d4f16edcc8a336e6bccf9",
        "size": 103171
    },
    "dev/solidcraft/0.61.0/commands/solid.box.json": {
        "sha": "8a6922d7e1e558100aafe35956b6074c3d310957",
        "size": 941
    },
    "dev/solidcraft/0.61.0/describe/solid.box.json": {
        "sha": "cfbc3e9f5a3f6167416f395f26461ba6c5881351",
        "size": 13367
    },
    "dev/solidcraft/0.61.0/changes-from-0.57.0.json": {
        "sha": "7c41776bb57ab4d85015abafd71bfd4e55f8b46b",
        "size": 333472
    },
    "dev/solidcraft/0.61.0/schema-changes-from-0.57.0.json": {
        "sha": "d7585382e533e58d629eabdc86b285606eb70e0d",
        "size": 1677265
    },
    "dev/mitcad/0.86.0/index.html": {
        "sha": "f8e4c7f87d4e2dad17d3f1c14186b8555e3ad989",
        "size": 149164
    },
    "dev/mitcad/0.86.0/changes.html": {
        "sha": "ec410529681e7c84a4fb6eaeac3e761e930c35c1",
        "size": 52294
    },
    "dev/mitcad/0.86.0/commands/add_feature.html": {
        "sha": "f6776929b45d85af6f2a96e46c9aaaa5e5de11f5",
        "size": 323211
    },
    "dev/mitcad/0.86.0/commands/add_feature.json": {
        "sha": "807e12c084a0a0eac3019cc366b951ee5c5ad4b8",
        "size": 125376
    },
    "dev/mitcad/0.86.0/native-changes-from-0.83.0.json": {
        "sha": "fc86322412a95b7f1dda37d71819542d46781c98",
        "size": 10317433
    },
    "dev/mitcad/0.86.0/schemas/add_feature.json": {
        "sha": "23468b102be81daac453d30524392e2dba012850",
        "size": 7323
    }
}
RETIRED = [
    "solidcraft/0.57.0/",
    "solidcraft/0.57.0/changes.html",
    "mitcad/0.83.0/",
    "mitcad/0.83.0/changes.html",
    "dev/solidcraft/0.57.0/",
    "dev/solidcraft/0.57.0/changes.html",
    "dev/mitcad/0.83.0/",
    "dev/mitcad/0.83.0/changes.html"
]


def fetch(path):
    route = path.removesuffix("index.html") if path.endswith("index.html") else path
    url = BASE + route + "?verification=" + PAGES_COMMIT
    request = urllib.request.Request(url, headers={"User-Agent": "CAD-reference-qualification", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=60) as response:
        if response.status != 200:
            raise RuntimeError(f"{path}: HTTP {response.status}")
        return response.read()


def main():
    for path, expected in EXPECTED.items():
        data = fetch(path)
        digest = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        if digest != expected["sha"] or len(data) != expected["size"]:
            raise RuntimeError(f"{path}: expected {expected}, received {digest}/{len(data)}")
        print(f"PASS {path}: {len(data)} bytes, Git blob {digest}", flush=True)
    for path in RETIRED:
        try:
            fetch(path)
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise
            print(f"PASS retired {path}: HTTP 404", flush=True)
        else:
            raise RuntimeError(f"Retired URL is still served: {path}")
    print(f"Verified {len(EXPECTED)} exact live files and {len(RETIRED)} retired routes", flush=True)


if __name__ == "__main__":
    main()
