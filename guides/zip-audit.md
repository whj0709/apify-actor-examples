# The first ZIP opened fine. Where were the other 12 files?

A catalog test at Lei Wang Labs saved **100 files**. Downloading only the first ZIP would have delivered **88**. We checked the other two archives before treating the batch as complete.

[Get the n8n workflow](../n8n/zip-from-dataset.json) · [Import instructions](../n8n/README.md) · [Dataset to ZIP input and price](../actors/dataset-to-zip/README.md)

## What we measured

We used 90 images and 10 PDFs in a live Apify Actor run. We later reopened the stored ZIPs, checked their CRCs and matched the files against the run-wide manifest by archive, path and SHA-256. Counts below exclude the manifest inside each ZIP.

| Archive | Files in this part | Total delivered so far |
| --- | ---: | ---: |
| files-001.zip | 88 | 88 |
| files-002.zip | 6 | 94 |
| files-003.zip | 6 | 100 |

All 100 paths checked out. There were **99 distinct content hashes**. Two products shared the same file, and both needed their own copy. Counting unique hashes would understate delivery. Counting just the files in the first archive would miss two entire groups. The split depends on the input and run settings.

## What to check in n8n

1. Open **Inspect counts and list parts**. Read `saved`, `failed`, `skipped` and `skippedForBudget` **once**. These are run totals repeated on every item. Sum only the per-part `count` and compare it with `saved`.
2. In **Download every ZIP part**, keep every binary item. Pass each one to your storage step and preserve its archive name. A valid first ZIP says nothing about the other downloads.
3. Get the run-wide `manifest.csv` from the run's default key-value store. The manifest inside each ZIP covers only that part. Review failed and skipped rows separately before retrying.

We replayed the saved summary through the public workflow's listing code offline. It returned three items with counts of 88, 6 and 6. An empty parts list raised an error. This replay tested the listing step only. We did not repeat the live run through n8n.

## Check a download locally

Save the run-wide manifest and every ZIP from **one run** in a clean folder. Save this as `check.py` there and run `python3 check.py`. It reads each expected member without extracting it and reports the first missing or mismatched entry. Use it on your own trusted exports.

```python
import csv
import hashlib
import zipfile
from collections import defaultdict
from pathlib import Path

expected = defaultdict(dict)
with open("manifest.csv", encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        if row["status"] != "saved":
            continue
        name, path = row["archive"], row["path"]
        if not name or Path(name).name != name or not name.endswith(".zip"):
            raise SystemExit("Invalid archive name")
        if path in expected[name]:
            raise SystemExit(f"Duplicate manifest row for {name} / {path}")
        expected[name][path] = row["sha256"]

if not expected:
    raise SystemExit("No saved files in this manifest")
hashes = set()
for name, members in expected.items():
    if not Path(name).is_file():
        raise SystemExit(f"Missing {name}")
    with zipfile.ZipFile(name) as archive:
        for path, digest in members.items():
            if archive.namelist().count(path) != 1:
                raise SystemExit(f"Missing or repeated member in {name} / {path}")
            if hashlib.sha256(archive.read(path)).hexdigest() != digest:
                raise SystemExit(f"Content mismatch in {name} / {path}")
            hashes.add(digest)
print(sum(map(len, expected.values())), "saved files verified,", len(hashes), "unique hashes")
```

This checks saved rows only. Compare them with your original request to spot missing inputs or budget skips.

**Cost and ownership.** We maintain the paid [Apify Actor](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=guide&utm_campaign=zip_audit). The local check and workflow download are free. Executing the workflow starts a metered run. At $0.003 per unique file, the sample's $0.01 limit covers up to three billable files. Try a tiny batch first. A 100-file batch needs a separate budget.
