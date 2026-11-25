"""Read-only structural DOCX check; native opening and visual QA remain separate."""

import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import posixpath
from urllib.parse import unquote, urldefrag
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

REL = "http://schemas.openxmlformats.org/package/2006/relationships"
DRAWING = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
DC = "http://purl.org/dc/elements/1.1/"


def inspect(path, expected_title=None, expected_images=None):
    result = {
        "file": str(Path(path).resolve()),
        "errors": [],
        "warnings": [],
        "title": None,
        "subject": None,
        "embedded_image_references": 0,
        "native_application_check": "not_performed",
        "visual_review": "not_performed",
    }
    errors = result["errors"]
    try:
        with ZipFile(path) as archive:
            entries = archive.namelist()
            names = set(entries)
            duplicates = [name for name, count in Counter(entries).items() if count > 1]
            if duplicates:
                errors.append({"duplicate_zip_entries": duplicates})
            bad_entry = archive.testzip()
            if bad_entry:
                errors.append({"corrupt_zip_entry": bad_entry})
            for name in ["[Content_Types].xml", "_rels/.rels", "word/document.xml"]:
                if name not in names:
                    errors.append({"missing_required_part": name})
            trees = {}
            for name in sorted(names):
                if name.endswith((".xml", ".rels")):
                    try:
                        trees[name] = ET.fromstring(archive.read(name))
                    except ET.ParseError as error:
                        errors.append({"invalid_xml": name, "detail": str(error)})
            image_relations = set()
            for name, tree in trees.items():
                if not name.endswith(".rels"):
                    continue
                folder = PurePosixPath(name).parent.parent.as_posix()
                source_name = PurePosixPath(name).name[:-5]
                source = posixpath.normpath(posixpath.join(folder, source_name))
                for relation in tree.findall("{" + REL + "}Relationship"):
                    if relation.get("TargetMode") == "External":
                        continue
                    raw_target = relation.get("Target", "")
                    target = unquote(urldefrag(raw_target)[0])
                    if target.startswith("/"):
                        target = posixpath.normpath(target.lstrip("/"))
                    else:
                        target = posixpath.normpath(posixpath.join(folder, target))
                    if target not in names:
                        errors.append({"missing_relationship_target": target, "from": name})
                    if relation.get("Type", "").endswith("/image"):
                        image_relations.add((source, relation.get("Id")))
            for name, tree in trees.items():
                for image in tree.iter("{" + DRAWING + "}blip"):
                    rid = image.get("{" + R + "}embed")
                    if rid:
                        if (name, rid) not in image_relations:
                            errors.append({"unresolved_image_reference": rid, "from": name})
                        result["embedded_image_references"] += 1
                for element in tree.iter():
                    local_name = element.tag.rsplit("}", 1)[-1]
                    if local_name in ["docPr", "cNvPr"]:
                        value = element.get("name", "")
                        if "codex-clipboard" in value.lower():
                            result["warnings"].append({"technical_object_name": value, "part": name})
            core = trees.get("docProps/core.xml")
            if core is not None:
                result["title"] = core.findtext("{" + DC + "}title")
                result["subject"] = core.findtext("{" + DC + "}subject")
            if expected_title is not None and (result["title"] or "").strip() != expected_title.strip():
                errors.append({"title_mismatch": {"expected": expected_title, "actual": result["title"]}})
            if expected_images is not None and result["embedded_image_references"] != expected_images:
                errors.append({"image_count_mismatch": {"expected": expected_images, "actual": result["embedded_image_references"]}})
    except (OSError, BadZipFile, RuntimeError, EOFError, NotImplementedError, ValueError) as error:
        errors.append({"unreadable_docx": str(error)})
    result["status"] = "pass" if not errors else "fail"
    result["scope"] = "ZIP/XML/relationships and requested properties only; not assignment fidelity"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expected-title")
    parser.add_argument("--expected-images", type=int)
    args = parser.parse_args()
    if args.expected_images is not None and args.expected_images < 0:
        parser.error("--expected-images must be non-negative")
    result = inspect(args.file, args.expected_title, args.expected_images)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
