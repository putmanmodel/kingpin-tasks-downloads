#!/usr/bin/python3
"""Trusted offline transfer verifier. Invoke outside the unsigned candidate."""
import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tarfile
import tempfile
from pathlib import Path, PurePosixPath

MAX_ARCHIVE = 200 * 1024 * 1024
MAX_EXPANDED = 475 * 1024 * 1024
PREFIX = "kingpin-tasks-linux-"
R7_SHA = "a4177ee5c3f35c91b7e9605b1acd8650b60fdadf566d44e8c9d78635b918bdbf"
SDK_SHA = "fcf6db3f48a7c1004a87c90bfb79ca03a4e693cf5b381a2d602cdf2fc198f6db"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def copy_hash(source, target, maximum):
    sha = hashlib.sha256()
    size = 0
    while block := source.read(1024 * 1024):
        size += len(block)
        require(size <= maximum, "Archive size limit exceeded.")
        sha.update(block)
        target.write(block)
    return sha.hexdigest()


def extract(stream, root, prefix):
    actual = {}
    total = 0
    with tarfile.open(fileobj=stream, mode="r:gz") as archive:
        for member in archive:
            name = PurePosixPath(member.name)
            require(member.name == name.as_posix() and len(name.parts) >= 2 and name.parts[0] == prefix
                    and ".." not in name.parts and not re.search(r"[\\\x00-\x1f\x7f]", member.name),
                    "Invalid archive path.")
            key = name.relative_to(prefix).as_posix()
            total += member.size
            require(member.isfile() and member.mode in (0o600, 0o700) and key not in actual
                    and len(actual) < 10000 and total <= MAX_EXPANDED,
                    "Expected a bounded archive of unique ordinary files.")
            path = root / key
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with archive.extractfile(member) as source, path.open("xb") as target:
                digest = copy_hash(source, target, member.size)
            path.chmod(member.mode)
            actual[key] = {"sha256": digest, "executable": member.mode == 0o700}
    manifest_pin = actual.pop("manifest.json")["sha256"]
    manifest = json.loads((root / "manifest.json").read_bytes())
    require(manifest["protocol"] == "LNX-03/1" and manifest["platform"] == prefix.removeprefix("kingpin-tasks-")
            and manifest["baseline_sha256"] == R7_SHA and manifest["runtime_sha256"] == SDK_SHA
            and manifest["node"] == "24.24.0" and manifest["files"] == actual,
            "Manifest identity or authenticated inventory differs.")
    require(all(actual[name]["executable"] for name in ("install", "node/bin/node", "python/bin/python3.14"))
            and {"installer/setup.js", "installer/guard.py", "app/evidence/worker.py"} <= actual.keys(),
            "Candidate entry points are missing.")
    return manifest_pin


def authenticate(archive, expected, destination, target):
    require(re.fullmatch(r"[0-9a-f]{64}", expected), "Supply an independently trusted SHA-256.")
    require(destination.is_absolute() and destination.parent.resolve(strict=True) == destination.parent,
            "Use a fresh absolute staging path under your private directory.")
    require(not os.path.lexists(destination), "Staging destination already exists.")
    parent = destination.parent.stat()
    require(parent.st_uid == os.getuid() and parent.st_mode & 0o7777 == 0o700,
            "Staging parent must be owned and mode 0700.")
    with tempfile.TemporaryFile(dir=destination.parent) as verified:
        with os.fdopen(os.open(archive, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as source:
            info = os.fstat(source.fileno())
            require(stat.S_ISREG(info.st_mode) and info.st_size <= MAX_ARCHIVE, "Expected a bounded regular archive.")
            require(copy_hash(source, verified, MAX_ARCHIVE) == expected, "Archive SHA-256 differs from the trusted digest.")
        verified.seek(0)
        with tempfile.TemporaryDirectory(prefix=".lnx03-", dir=destination.parent) as scratch:
            root = Path(scratch) / "payload"
            root.mkdir(mode=0o700)
            manifest_pin = extract(verified, root, PREFIX + target)
            # Reserve the destination exclusively before moving the verified root.
            destination.mkdir(mode=0o700)
            os.rename(root, destination)
    return {"archive_sha256": expected, "manifest_sha256": manifest_pin, "payload": str(destination)}


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("sha256")
    parser.add_argument("destination", type=Path)
    parser.add_argument("--target", choices=("arm64", "amd64"), required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(authenticate(args.archive, args.sha256, args.destination, args.target)))
    except (ValueError, OSError, KeyError, TypeError, tarfile.TarError) as error:
        sys.exit(f"Candidate authentication failed: {error}")
