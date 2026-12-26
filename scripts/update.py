"""Update only from a newer stable release with two verified Mac archives."""
import hashlib
import json
from pathlib import Path
import re
from string import Template
import subprocess
import tempfile

REPO = "n1snt/retto"
CASK = Path("Casks/retto.rb")
TEMPLATE = Template(Path(__file__).with_name("retto.rb.in").read_text())


def version(value):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value):
        raise ValueError(f"Expected stable release, got {value!r}")
    return tuple(map(int, value.split(".")))


def verified_cask(release, directory):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not tag.startswith("v"):
        raise ValueError("Expected a published stable version")
    v = tag[1:]
    version(v)
    zips = {arch: f"Retto-{v}-macOS-{arch}.zip" for arch in ("arm64", "x86_64")}
    files = [*zips.values(), "retto.rb", "SHA256SUMS"]
    assets = {asset["name"]: asset for asset in release["assets"]}
    if set(assets) != set(files):
        raise ValueError("Unexpected release files")
    sha = {}
    for name in files:
        sha[name] = hashlib.sha256((directory / name).read_bytes()).hexdigest()
        if assets[name]["digest"] != "sha256:" + sha[name]:
            raise ValueError(f"GitHub digest mismatch: {name}")
    sums = "".join(f"{sha[name]}  {name}\n" for name in files[:-1])
    if (directory / "SHA256SUMS").read_text() != sums:
        raise ValueError("Invalid checksums")
    expected = TEMPLATE.substitute(version=v, **{a: sha[n] for a, n in zips.items()})
    if (directory / "retto.rb").read_text() != expected:
        raise ValueError("Recipe changed beyond version or digests; review before updating")
    return expected


def update():
    result = subprocess.run(["gh", "api", f"repos/{REPO}/releases/latest"],
                            capture_output=True, text=True)
    if result.returncode and "HTTP 404" in result.stderr and not CASK.exists():
        print("Waiting for first stable release")
        return
    result.check_returncode()
    release = json.loads(result.stdout)
    tag = release["tag_name"]
    if not tag.startswith("v") or release["draft"] or release["prerelease"]:
        raise ValueError("Expected a stable release")
    latest = version(tag[1:])
    if CASK.exists():
        current = re.search(r'^  version "([^"]+)"$', CASK.read_text(), re.M)
        if not current:
            raise ValueError("Cannot determine installed cask version")
        if latest <= version(current[1]):
            print("Already current or newer")
            return
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gh", "release", "download", tag, "--repo", REPO,
                        "--dir", tmp, "--pattern", "*"], check=True)
        recipe = verified_cask(release, Path(tmp))
    CASK.parent.mkdir(exist_ok=True)
    CASK.write_text(recipe)
    print("Verified", tag)


if __name__ == "__main__":
    update()
