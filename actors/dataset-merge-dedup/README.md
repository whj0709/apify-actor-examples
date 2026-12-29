# Merge Apify datasets and remove duplicates by key

Combine product feeds, keep the latest price per SKU and explain which record won. You can also send only new or changed rows to a downstream spreadsheet.

[Trace a duplicate SKU](../../guides/latest-price-by-sku.md) · [Get the n8n workflow](../../n8n/latest-price.json) · [Import instructions](../../n8n/README.md)

**[Open on Apify](https://apify.com/leiwanglabs/dataset-merge-diff-by-key?utm_source=github&utm_medium=guide&utm_campaign=deduplicate)** · [Sample JSON](../../examples/deduplicate.json) · [All five guides](../../README.md)

**$0.25 per 1,000 output rows**. The three input rows in this example produce two output rows for **$0.0005** in total. Discarded duplicates and unchanged records have no event charge.

## Try the sample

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

Preview the input offline from the repository root with `python3 examples/try_example.py deduplicate`. For a live run, paste the JSON into the Actor's input editor, check the current price and set a spending limit. Use only data you have permission to process.

## Verify the winning rows

| SKU | Price retained | Date | Why |
| --- | ---: | --- | --- |
| A-01 | 13 | 2026-10-02 | Row 3 is newer than row 1. |
| B-02 | 24 | 2026-10-01 | Only row 2 has this key. |

Open the dataset or `clean.csv` to see the winners. In `audit.csv`, the older A-01 has `keptRow` equal to 3. If two timestamps tie, the first wins. Check the audit for invalid dates or missing keys before relying on the totals.

## Compare two stores with a prior snapshot

Replace the sample entirely and supply real dataset IDs. Here the same SKU in two stores remains two records. The last occurrence wins within a store. Only price and stock changes trigger delivery for existing products.

```json
{
  "datasetId": "CURRENT_DATASET_ID",
  "secondDatasetId": "SECOND_DATASET_ID",
  "previousDatasetId": "PREVIOUS_SNAPSHOT_ID",
  "keyFields": ["store", "sku"],
  "compareFields": ["price", "stock"],
  "keep": "last"
}
```

Omit `previousDatasetId` for a full deduplicated export. Keep a complete snapshot for the next baseline. A changes-only export leaves out unchanged keys. Removed products are excluded. The limits are 100,000 current rows (48 MiB) and 100,000 baseline rows (32 MiB).

[Download files from the winning rows](../dataset-to-zip/README.md) when your source includes direct image or document links.

---

[Client setup and billing](../../README.md) · [More examples](../../guides/more-recipes.md) · [Lei Wang Labs](https://apify.com/leiwanglabs)

[Use this Actor in a recurring catalog workflow](../../n8n/business/README.md) · [Local test results](../../n8n/business/RESULTS.md)
