"""File Integrity Monitor: detects added, modified and deleted files using SHA-256."""

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

DEFAULT_BASELINE = "hashes.json"
DEFAULT_LOG = "changes.log"


def hash_file(path):
    hash_object = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(8192):
            hash_object.update(chunk)
    return hash_object.hexdigest()


def scan_folder(folder, exclude=(), recursive=True):
    """Return {relative/posix/path: sha256} for every file in folder.

    Paths in `exclude` (the baseline and log files) are skipped.
    """
    folder = Path(folder)
    excluded = {Path(p).resolve() for p in exclude}
    pattern = folder.rglob("*") if recursive else folder.iterdir()
    hashes = {}
    for item in sorted(pattern):
        if not item.is_file() or item.resolve() in excluded:
            continue
        try:
            hashes[item.relative_to(folder).as_posix()] = hash_file(item)
        except OSError as error:
            print(f"[!] Could not read {item}: {error}")
    return hashes


def compare_hashes(old, new):
    """Return a list of (event, path) tuples, sorted by path."""
    changes = []
    for path, old_hash in old.items():
        if path not in new:
            changes.append(("deleted", path))
        elif new[path] != old_hash:
            changes.append(("modified", path))
    for path in new:
        if path not in old:
            changes.append(("added", path))
    return sorted(changes, key=lambda c: c[1])


def load_baseline(path):
    path = Path(path)
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def save_baseline(path, hashes):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(hashes, f, indent=4, sort_keys=True)


def log_changes(log_path, changes):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_path, "a", encoding="utf-8") as log_file:
        for event, path in changes:
            log_file.write(f"[{timestamp}] {event.upper()}: {path}\n")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="File Integrity Monitor")
    parser.add_argument("-f", "--folder", required=True, help="Folder to monitor")
    parser.add_argument("-b", "--baseline", default=DEFAULT_BASELINE,
                        help=f"Baseline hash file (default: {DEFAULT_BASELINE})")
    parser.add_argument("-l", "--log", default=DEFAULT_LOG, help=f"Change log file (default: {DEFAULT_LOG})")
    parser.add_argument("--no-recursive", action="store_true", help="Only check the top-level folder")
    parser.add_argument("--init", action="store_true", help="Create a new baseline without comparing")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    folder = Path(args.folder)
    if not folder.is_dir():
        raise SystemExit(f"[x] Not a folder: {folder}")

    current = scan_folder(folder, exclude=(args.baseline, args.log), recursive=not args.no_recursive)
    baseline = None if args.init else load_baseline(args.baseline)

    if baseline is None:
        save_baseline(args.baseline, current)
        print(f"[*] Baseline created with {len(current)} files -> {args.baseline}")
        return []

    changes = compare_hashes(baseline, current)
    if changes:
        for event, path in changes:
            print(f"[!] {event.upper():8} {path}")
        log_changes(args.log, changes)
    else:
        print(f"[+] No changes in {len(current)} files.")

    save_baseline(args.baseline, current)
    return changes


if __name__ == "__main__":
    main()
