#!/usr/bin/env python3
"""Print a directory tree with file sizes. Stdlib only, read-only."""

import argparse
import os
import sys


def human_size(n):
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def walk(path, prefix, depth, max_depth, show_hidden):
    try:
        entries = sorted(os.listdir(path), key=lambda s: s.lower())
    except OSError as exc:
        print(f"{prefix}[unreadable: {exc.strerror}]")
        return 0, 0
    if not show_hidden:
        entries = [e for e in entries if not e.startswith(".")]
    files = dirs = 0
    for i, name in enumerate(entries):
        full = os.path.join(path, name)
        last = i == len(entries) - 1
        branch = "`-- " if last else "|-- "
        if os.path.isdir(full) and not os.path.islink(full):
            dirs += 1
            print(f"{prefix}{branch}{name}/")
            if depth < max_depth:
                f, d = walk(full, prefix + ("    " if last else "|   "),
                            depth + 1, max_depth, show_hidden)
                files += f
                dirs += d
        else:
            files += 1
            try:
                size = human_size(os.path.getsize(full))
            except OSError:
                size = "?"
            print(f"{prefix}{branch}{name} ({size})")
    return files, dirs


def main(argv=None):
    p = argparse.ArgumentParser(description="Print a directory tree with file sizes.")
    p.add_argument("path", nargs="?", default=".", help="directory to list (default: .)")
    p.add_argument("--depth", type=int, default=3, help="max depth (default: 3)")
    p.add_argument("--hidden", action="store_true", help="include dotfiles")
    args = p.parse_args(argv)
    if not os.path.isdir(args.path):
        print(f"error: not a directory: {args.path}", file=sys.stderr)
        return 2
    if args.depth < 1:
        print("error: --depth must be at least 1", file=sys.stderr)
        return 2
    print(args.path.rstrip("/") + "/")
    files, dirs = walk(args.path, "", 1, args.depth, args.hidden)
    print(f"\n{dirs} directories, {files} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
