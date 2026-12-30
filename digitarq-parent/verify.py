"""Recheck one public DigitArq catalogue example. No scans or names are saved."""

import json
import subprocess
import sys
from ssl import SSLCertVerificationError
from urllib.error import URLError
from urllib.request import urlopen

API = "https://digitarq.arquivos.pt/api/"
ITEM = "b49221a95f0e47b1be7e5ca618e4c69b"
BUNDLE = "402542d8a7694ddbb9229f64cae28918"
REF = "PT/ADBJA/DIO/CEBJA/003/0285"
FILES = {
    1837: "36564141",
    1839: "36564143",
    1861: "36564158",
    1863: "36564178",
}


def get(path):
    url = API + path
    try:
        with urlopen(url, timeout=20) as response:
            return json.load(response)
    except URLError as error:
        if not isinstance(error.reason, SSLCertVerificationError):
            raise
        # Some virtual environments lack the system trust store. Keep TLS checks on.
        return json.loads(subprocess.check_output(
            ["curl", "--disable", "-fsS", "--max-time", "20", url]
        ))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify():
    item = get("docs/details/" + ITEM)
    check(item["id"] == ITEM and item["value"] == REF + "/00079", "Item changed")
    check(item["hasImages"] is False, "Item image flag changed")
    check(item["dateInitial"]["value"] == "1865-02-04", "Item start date changed")
    check(item["dateFinal"]["value"] == "1865-02-10", "Item end date changed")
    print("Item 00079 | hasImages=false | 1865-02-04 to 1865-02-10")

    parent_id = item["parent"]["id"]
    check(parent_id == BUNDLE, "Parent link changed")
    parent = get("docs/details/" + parent_id)
    check(parent["id"] == parent_id and parent["value"] == REF, "Bundle changed")
    check(parent["hasImages"] is True, "Bundle image flag changed")
    print("Parent 0285 | hasImages=true | parent ID matches")

    # Check only the catalogue window containing the three readings and the next cover.
    start = min(FILES)
    count = max(FILES) - start + 1
    listing = get(f"rdigital/{parent_id}?fromIndex={start - 1}&max={count}")
    check(listing["total"] == 1908, "Bundle file count changed")
    print("Bundle 0285 | 1,908 files in total")
    for number, expected in FILES.items():
        entry = listing["results"][number - start]
        check(entry["name"] == REF.replace("/", "-") + f"_m{number}.jpg"
              and str(entry["id"]) == expected, f"Check file m{number}")
        print(f"m{number} | fileId={expected}")
    print("PASS | Catalogue dates, parent link, image flags, count and file IDs match.")
    print("Manual review | Read m1837, m1839 and m1861. Check the next cover at m1863.")


if __name__ == "__main__":
    try:
        verify()
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError, TypeError, IndexError) as error:
        sys.exit(f"Could not verify the recorded example. Recheck DigitArq. {error}")
