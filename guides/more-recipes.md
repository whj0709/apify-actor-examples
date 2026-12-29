# Three more ways to process a product feed

[Merge & deduplicate](../actors/dataset-merge-dedup/README.md) · [PDF text extraction](../actors/pdf-text-extractor/README.md) · [Image conversion](../actors/image-converter/README.md) · [All five guides](../README.md)

[Client setup and billing](../README.md) · [Download original files](dataset-to-zip.md)

## [Keep the latest price for each SKU](https://apify.com/leiwanglabs/dataset-merge-diff-by-key?utm_source=github&utm_medium=guide&utm_campaign=first_batch)

Open the dataset. Expect two rows. A-01 should have price 13 and B-02 should have price 24. In `audit.csv`, the older A-01 points to row 3. Compare future runs against a full snapshot to export only new and changed rows. Deletions are excluded.

```json
{
  "keyFields": [
    "sku"
  ],
  "keep": "latest",
  "dateField": "updatedAt",
  "items": [
    {
      "sku": "A-01",
      "price": 11,
      "updatedAt": "2026-10-01"
    },
    {
      "sku": "B-02",
      "price": 24,
      "updatedAt": "2026-10-01"
    },
    {
      "sku": "A-01",
      "price": 13,
      "updatedAt": "2026-10-02"
    }
  ]
}
```

## [Resize product photos and measure file savings](https://apify.com/leiwanglabs/bulk-image-optimizer-by-sku?utm_source=github&utm_medium=guide&utm_campaign=first_batch)

Look for `savedPercent` in the dataset and a WebP file under `0001-AF-1438/` in the ZIP. A previous example converted 13,101 bytes to 7,440 bytes. Your results can differ. Negative savings mean the new file is larger.

```json
{
  "items": [
    {
      "sku": "AF-1438",
      "url": "https://cdn-shop.adafruit.com/310x233/1438-00.jpg"
    }
  ],
  "format": "webp",
  "maxEdge": 800,
  "quality": 80
}
```

## [Create a searchable PDF index with page references](https://apify.com/leiwanglabs/batch-pdf-text-by-page?utm_source=github&utm_medium=guide&utm_campaign=first_batch)

Check `pages[].page` and `pages[].text`. Use the PDF ID and page number as the citation. Download TXT, Markdown and JSON in the ZIP. You can select up to 50 pages from each text PDF. Scans require separate OCR.

```json
{
  "items": [
    {
      "sku": "UNO-R3",
      "url": [
        "https://docs.arduino.cc/resources/pinouts/A000066-full-pinout.pdf",
        "https://docs.arduino.cc/resources/schematics/A000066-schematics.pdf"
      ]
    }
  ]
}
```

## Try three output checks offline

Save this block as `catalog_checks.py` and run `python3 catalog_checks.py`. It uses invented output rows, makes no requests and needs no credentials. Replace one list at a time with exported rows when you are ready.

```python
# Did the three-row price example keep the expected two winners?
prices = [{"sku": "A-01", "price": 13}, {"sku": "B-02", "price": 24}]
actual = sorted((r["sku"], r["price"]) for r in prices)
print("Price check", "OK" if actual == [("A-01", 13), ("B-02", 24)] else "review rows")

# Two manuals for one product can both have a page 1.
docs = [
    {"row": 1, "index": 1, "sku": "UNO-R3", "pages": [{"page": 1, "text": "Pinout"}]},
    {"row": 1, "index": 2, "sku": "UNO-R3", "pages": [{"page": 1, "text": "Schematic"}]},
]
for doc in docs:
    for page in doc.get("pages") or []:
        key = (doc["sku"], doc["row"], doc["index"], page["page"])
        print("Citation", key, page["text"][:40])

# Which converted images grew?
photos = [{"sku": "A", "savedPercent": 18}, {"sku": "B", "savedPercent": -4}]
for photo in photos:
    savings = photo.get("savedPercent")
    if savings is None or savings < 0:
        print("Review image", photo["sku"])
```

Expect a passing price check, two distinct citations and a review flag for B. Row and link positions identify a document within one run. Keep a run identifier alongside the citation if you combine batches. A missing savings value also needs review.
