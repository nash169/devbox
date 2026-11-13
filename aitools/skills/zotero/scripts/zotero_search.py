#!/usr/bin/env python3
"""Search a Zotero library and print the matching items with their PDF paths."""

import argparse
import shutil
import sqlite3
import sys
import tempfile
import unicodedata
from pathlib import Path

FIELDS = (
    "title",
    "date",
    "DOI",
    "publicationTitle",
    "proceedingsTitle",
    "bookTitle",
    "archiveID",
    "extra",
)


def normalize(text):
    """Lowercase and strip accents, so 'scholkopf' matches 'Schölkopf'."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def copy_database(data_dir, tmp_dir):
    """Copy zotero.sqlite and its journal files into tmp_dir and return the copy.

    While Zotero runs it holds an exclusive lock on the database and keeps recent
    writes in the -wal file, so the library is read from a private copy of both.
    """
    db = data_dir / "zotero.sqlite"
    for suffix in ("", "-wal", "-journal"):
        src = db.with_name(db.name + suffix)
        if src.exists():
            shutil.copyfile(src, tmp_dir / src.name)
    return tmp_dir / db.name


def pdf_path(path, key, data_dir):
    """Resolve an attachment path; stored files are 'storage:<name>' in storage/<key>/."""
    if path.startswith("storage:"):
        return data_dir / "storage" / key / path.removeprefix("storage:")
    return Path(path)


def load_items(con, data_dir):
    """Return the library's regular items and standalone PDFs, keyed by itemID."""
    items = {}
    rows = con.execute(
        """SELECT i.itemID, i.key, t.typeName, i.dateAdded
           FROM items i JOIN itemTypesCombined t USING (itemTypeID)
           WHERE t.typeName NOT IN ('note', 'annotation')
             AND i.itemID NOT IN (SELECT itemID FROM deletedItems)"""
    )
    for item_id, key, item_type, added in rows:
        items[item_id] = {
            "key": key,
            "type": item_type,
            "added": added,
            "fields": {},
            "creators": [],
            "tags": [],
            "pdfs": [],
        }

    placeholders = ", ".join("?" * len(FIELDS))
    rows = con.execute(
        f"""SELECT d.itemID, f.fieldName, v.value
            FROM itemData d
            JOIN fieldsCombined f USING (fieldID)
            JOIN itemDataValues v USING (valueID)
            WHERE f.fieldName IN ({placeholders})""",
        FIELDS,
    )
    for item_id, name, value in rows:
        if item_id in items:
            items[item_id]["fields"][name] = str(value)

    rows = con.execute(
        """SELECT ic.itemID, c.firstName, c.lastName
           FROM itemCreators ic JOIN creators c USING (creatorID)
           ORDER BY ic.itemID, ic.orderIndex"""
    )
    for item_id, first, last in rows:
        if item_id in items:
            items[item_id]["creators"].append((first or "", last or ""))

    rows = con.execute("SELECT it.itemID, t.name FROM itemTags it JOIN tags t USING (tagID)")
    for item_id, name in rows:
        if item_id in items:
            items[item_id]["tags"].append(name)

    rows = con.execute("SELECT itemID, parentItemID, contentType, path FROM itemAttachments")
    for item_id, parent_id, content_type, path in rows:
        if item_id not in items or not path:
            continue
        if content_type != "application/pdf" and not path.lower().endswith(".pdf"):
            continue
        owner = items.get(item_id if parent_id is None else parent_id)
        if owner is not None:
            owner["pdfs"].append(pdf_path(path, items[item_id]["key"], data_dir))

    # Child PDFs are now listed on their parent; keep attachments only if standalone PDFs.
    return {i: item for i, item in items.items() if item["type"] != "attachment" or item["pdfs"]}


def authors(creators):
    names = [last or first for first, last in creators]
    if len(names) > 2:
        return f"{names[0]} et al."
    return " & ".join(names) or "Unknown author"


def year(fields):
    # Zotero stores dates as "YYYY-MM-DD <original text>".
    value = fields.get("date", "")[:4]
    return value if value.isdigit() and value != "0000" else "n.d."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "terms",
        nargs="+",
        help="words that must all appear in the title, authors, year, DOI, venue, tags or extra field",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=Path.home() / "zotero",
        help="Zotero data directory (default: ~/zotero)",
    )
    parser.add_argument("--limit", type=int, default=20, help="maximum results to print (default: 20)")
    args = parser.parse_args()

    data_dir = args.data_dir.expanduser()
    if not (data_dir / "zotero.sqlite").is_file():
        sys.exit(f"Zotero database not found: {data_dir / 'zotero.sqlite'}")

    with tempfile.TemporaryDirectory() as tmp:
        con = sqlite3.connect(copy_database(data_dir, Path(tmp)))
        try:
            items = load_items(con, data_dir)
        finally:
            con.close()

    terms = [normalize(t) for t in " ".join(args.terms).split()]
    matches = []
    for item in items.values():
        fields = item["fields"]
        names = [f"{first} {last}" for first, last in item["creators"]]
        text = normalize(" ".join([*fields.values(), *item["tags"], *names]))
        if all(t in text for t in terms):
            title = normalize(fields.get("title", ""))
            matches.append((sum(t in title for t in terms), item["added"], item))
    # Most title hits first, then most recently added.
    matches.sort(key=lambda m: m[:2], reverse=True)

    if not matches:
        print("No matches.")
        return

    for n, (_, _, item) in enumerate(matches[: args.limit], 1):
        fields = item["fields"]
        print(f"{n}. {authors(item['creators'])} ({year(fields)}) {fields.get('title', '(untitled)')}")
        venue = fields.get("publicationTitle") or fields.get("proceedingsTitle") or fields.get("bookTitle")
        details = [d for d in (venue, fields.get("DOI") and f"DOI {fields['DOI']}") if d]
        if details:
            print("   " + " · ".join(details))
        for pdf in item["pdfs"]:
            print(f"   PDF: {pdf}" + ("" if pdf.is_file() else " (file not found)"))
        if not item["pdfs"]:
            print("   PDF: none")

    if len(matches) > args.limit:
        print(f"\n{len(matches) - args.limit} more not shown; add terms to narrow the search.")


if __name__ == "__main__":
    main()
