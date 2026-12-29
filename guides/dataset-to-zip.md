# Download product images and PDFs to ZIP by SKU

[Dataset to ZIP](../actors/dataset-to-zip/README.md) · [All five guides](../README.md)

[Open Dataset to ZIP](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=tutorial&utm_campaign=dataset_zip) · [Two-file input](../examples/download.json) · [Client setup](../README.md)

## Check the output before scaling

Try the two-file input. Both links point directly to PDF documents. If both succeed, open **Output → First ZIP if available**. Expect this layout.

```text
0001-UNO-R3/
    0001-001.pdf
    0001-002.pdf
manifest.csv
```

Use the manifest to match source rows with filenames. Two unique saved files cost $0.006. The same file shared across SKUs can appear in several folders while counting once in the run.

## Read a completed product scrape

Suppose each row in an Apify dataset contains `product.id` and an array of direct links called `product.images`. Select a dataset you can read, remove the sample `items` and supply the following mapping. Change field names to match your rows.

```json
{
  "datasetId": "YOUR_DATASET_ID",
  "skuField": "product.id",
  "urlField": "product.images"
}
```

For a run-success integration, pass `{{resource.defaultDatasetId}}` as the dataset ID in the upstream integration template. For manual runs, use an actual dataset ID. Set a spending limit before automating.

## Handle large batches and partial runs

- Use authorized direct HTTPS links to JPEG, PNG, WebP, GIF or PDF files. A product page is HTML and will fail. Each file can be up to 3 MiB.
- Start with a few rows. The default accepted-file budget is 64 MiB. Each run allows up to 500 candidate links.
- Inspect `SUMMARY.parts` in the run's default key-value store. Download every part and extract each separately into the same directory. Keep the full manifest.
- Review `failed.csv` and the eligible entries in `RETRY`. Correct access, size or budget issues first. A new run starts a new billing count.
- If nothing is saved, there is no archive. Inspect the dataset statuses before retrying.
