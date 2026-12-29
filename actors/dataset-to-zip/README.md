# Download product images and PDFs to ZIP by SKU

Turn direct file links from a product scrape into folders your catalog team can open. Each SKU gets its own folder. A CSV maps every source row to its saved file or failure reason.

**[Open on Apify](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=guide&utm_campaign=dataset_zip)** · [Sample JSON](../../examples/download.json) · [All five guides](../../README.md)

**$3 per 1,000 unique files saved**. Two different PDFs saved in one run cost **$0.006**. Identical content shared across SKUs can appear in several folders for one event. A new run starts a fresh count.

**Starting with a Shopify export?** [Check your CSV for free](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=github&utm_medium=readme&utm_campaign=catalog_images) and select **Back up originals as ZIP**. Preview the JSON before running anything. [See both output options](../../guides/shopify-images.md).

## Try the sample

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

Preview the input offline from the repository root with `python3 examples/try_example.py download`. For a live run, paste the JSON into the Actor's input editor, check the current price and set a spending limit. Use only data you have permission to process.

## Inspect the archive

Open **Output → First ZIP if available**. With both files saved, expect this layout.

```text
0001-UNO-R3/
    0001-001.pdf
    0001-002.pdf
manifest.csv
```

For larger jobs, check `SUMMARY.parts` in the default key-value store. Download each ZIP and extract the parts separately into one folder. Save the complete CSV from Output to reconcile the whole batch.

## Use a completed dataset

Replace the sample input with the mapping below. For a row with a nested product object, this reads its ID and direct image links. Substitute your own dataset ID and field names.

```json
{"datasetId": "YOUR_DATASET_ID", "skuField": "product.id", "urlField": "product.images"}
```

Use up to 500 rows and 500 candidate links. Each direct file must fit within 3 MiB. The default accepted-file budget is 64 MiB. A storefront page returns HTML and will fail. If an archive is missing, inspect the dataset and `failed.csv` for access, size and spending-limit problems before retrying.

[Automate after a scrape](../../guides/dataset-to-zip.md) · [Import the two ZIP workflows](../../n8n/README.md) · [Convert the photos instead](../image-converter/README.md)

---

[Client setup and billing](../../README.md) · [More examples](../../guides/more-recipes.md) · [Lei Wang Labs](https://apify.com/leiwanglabs)

[Use this Actor in a recurring catalog workflow](../../n8n/business/README.md) · [Local test results](../../n8n/business/RESULTS.md)
