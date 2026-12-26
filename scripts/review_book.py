#!/usr/bin/env python3
"""Index active LaTeX sources and report structural checks and review context."""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile


ROOT = Path(__file__).resolve().parents[1]
ENTRY = "数学-GPT再编.tex"
CACHE = ROOT / "build" / "review-index.json"
TOPICS = ROOT / "audit" / "topics.json"
PREFIXES = {"secref": "sec:", "chapref": "chap:"}
TOKEN = re.compile(
    r"\\(input|include|label|ref|eqref|pageref|autoref|secref|chapref)\*?"
    r"\s*\{([^\s{}\\#]+)\}|\\hyperref\s*\[([^\s{}\\#\]]+)\]"
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def parse(data):
    dependencies, labels, references = [], [], []
    cleaned = []
    for line in data.decode("utf-8-sig").splitlines():
        line = re.split(r"(?<!\\)(?:\\\\)*%", line, maxsplit=1)[0]
        cleaned.append(re.sub(r"\\verb\*?([^\w\s])[^\n]*?\1", "", line))
    body = "\n".join(cleaned)
    for match in TOKEN.finditer(body):
        line_number = body.count("\n", 0, match.start()) + 1
        command, target, hyper_target = match.groups()
        if command in ("input", "include"):
            dependency = Path(target)
            dependencies.append(
                (dependency if dependency.suffix else dependency.with_suffix(".tex")).as_posix()
            )
        elif command == "label":
            labels.append((target, line_number))
        else:
            references.append((hyper_target or PREFIXES.get(command, "") + target, line_number))
    return {"inputs": dependencies, "labels": labels, "refs": references}


def load_cache(version):
    try:
        saved = json.loads(CACHE.read_text(encoding="utf-8"))
        if saved["version"] == version:
            return saved["files"]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return {}


def save_cache(version, records):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=CACHE.parent, delete=False) as stream:
        json.dump({"version": version, "files": records}, stream, ensure_ascii=False)
        temporary = Path(stream.name)
    temporary.replace(CACHE)


def index_book(previous):
    records, pending, issues = {}, set(), []
    scanned = 0

    def visit(filename):
        nonlocal scanned
        if filename in pending:
            issues.append(f"Recursive TeX input: {filename}")
            return
        if filename in records:
            issues.append(f"Repeated TeX input: {filename}")
            return
        source = (ROOT / filename).resolve()
        if not source.is_relative_to(ROOT) or not source.is_file():
            issues.append(f"Missing or external TeX input: {filename}")
            return
        raw = source.read_bytes()
        fingerprint = digest(raw)
        entry = previous.get(filename, {})
        if entry.get("digest") != fingerprint:
            entry = {"digest": fingerprint, **parse(raw)}
            scanned += 1
        records[filename] = entry
        pending.add(filename)
        for dependency in entry["inputs"]:
            visit(dependency)
        pending.remove(filename)

    visit(ENTRY)
    return records, scanned, issues


def locate(records, key):
    locations = defaultdict(list)
    for filename, record in records.items():
        for target, line in record[key]:
            locations[target].append((filename, line))
    return locations


def print_context(topic, topics, labels, refs):
    queue, seen = [topic], set()
    while queue:
        current = queue.pop(0)
        if current in seen:
            continue
        seen.add(current)
        record = topics[current]
        print(f"\n{current}: {record['title']} ({record['status']})")
        if record["requires"]:
            print("  Requires: " + ", ".join(record["requires"]))
        for target in record["anchors"]:
            for filename, line in labels.get(target, []):
                print(f"  Read {filename}:{line} [{target}]")
        for target in record.get("references", []):
            print(f"  Source: {target}")
        queue.extend(record["requires"])

    for target in topics[topic]["anchors"]:
        for filename, line in refs.get(target, []):
            print(f"  Used by {filename}:{line} [{target}]")
    dependents = [name for name, record in topics.items() if topic in record["requires"]]
    if dependents:
        print("  Related downstream topics: " + ", ".join(dependents))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Reparse every active TeX input.")
    parser.add_argument("--topic", help="Show bounded context for a topic from audit/topics.json.")
    parser.add_argument("--list-topics", action="store_true", help="List available topic IDs.")
    args = parser.parse_args()
    topics = json.loads(TOPICS.read_text(encoding="utf-8"))
    if args.list_topics:
        for name, value in topics.items():
            print(f"{name}: {value['title']}")
        return 0
    if args.topic and args.topic not in topics:
        parser.error(f"Unknown topic: {args.topic}. Use --list-topics.")

    version = digest(Path(__file__).read_bytes())
    records, scanned, issues = index_book({} if args.full else load_cache(version))
    labels, refs = locate(records, "labels"), locate(records, "refs")
    for target, locations in labels.items():
        if len(locations) > 1:
            places = ", ".join(f"{name}:{line}" for name, line in locations)
            issues.append(f"Duplicate label {target}: {places}")
    for target in sorted(refs.keys() - labels.keys()):
        filename, line = refs[target][0]
        issues.append(f"Unresolved literal reference {target}: {filename}:{line}")
    for name, value in topics.items():
        for target in value["anchors"]:
            if target not in labels:
                issues.append(f"Unknown anchor {target} for topic {name}")
        for dependency in value["requires"]:
            if dependency not in topics:
                issues.append(f"Unknown dependency {dependency} for topic {name}")

    save_cache(version, records)
    print(f"TeX inputs: {len(records)}; parsed: {scanned}; reused: {len(records) - scanned}; "
          f"labels: {len(labels)}; literal reference targets: {len(refs)}.")
    for issue in issues:
        print(issue)
    if args.topic and not issues:
        print_context(args.topic, topics, labels, refs)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
