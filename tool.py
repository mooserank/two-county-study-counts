"""Count distinct identifiers within one observation period.

>>> counts([("A","X","Nassau","1"),("A","Y","Suffolk","2")])
(1, 2, 2, 1, 1, 1)
>>> counts([("A","","Nassau","1")] * 2)
(1, 0, 1, 1, 0, 0)
"""
import csv


def counts(rows):
    counties = {"Nassau": set(), "Suffolk": set()}
    owners, pages = set(), set()
    for row in rows:
        firm, owner, county, page = (v.strip() for v in row)
        if not firm or county not in counties:
            raise ValueError("each row needs a firm and Nassau or Suffolk")
        counties[county].add(firm)
        if owner:
            owners.add(owner)
        if page:
            pages.add(page)
    a, b = counties.values()
    return len(a | b), len(owners), len(pages), len(a), len(b), len(a & b)


def run(args):
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as f:
            rows = csv.reader(f)
            if next(rows, []) != ["firm", "owner", "county", "page"]:
                raise ValueError("expected firm,owner,county,page")
            result = counts(rows)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    for name, number in zip(("Firms", "Owners", "Pages", "Nassau firms",
                             "Suffolk firms", "Both counties"), result):
        print(f"{name}: {number}")

import argparse


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Count firms, owners and pages separately across Nassau and Suffolk without double counting.")
    parser.add_argument("file")
    run(parser.parse_args())
