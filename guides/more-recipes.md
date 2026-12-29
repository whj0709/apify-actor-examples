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
