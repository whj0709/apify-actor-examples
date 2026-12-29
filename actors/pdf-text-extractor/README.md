# Extract PDF text to Markdown and JSON with page numbers

Build a searchable index of product manuals. Keep each document ID and page number with the extracted text so a reader can find the original passage.

[Check the coverage of 32 pages](../../guides/pdf-page-coverage.md) · [Get the n8n workflow](../../n8n/pdf-pages.json) · [Import instructions](../../n8n/README.md)

**[Open on Apify](https://apify.com/leiwanglabs/batch-pdf-text-by-page?utm_source=github&utm_medium=guide&utm_campaign=pdf_text)** · [Sample JSON](../../examples/pdf.json) · [All five guides](../../README.md)

**$3 per 1,000 unique PDFs extracted**. Two unique PDFs with usable text cost **$0.006** together. The event is per successful document, independent of page count. Scanned pages require separate OCR.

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

Preview the input offline from the repository root with `python3 examples/try_example.py pdf`. For a live run, paste the JSON into the Actor's input editor, check the current price and set a spending limit. Use only data you have permission to process.

## Build a page index

1. In the dataset, look for `status` equal to `saved`. Compare `textPages` with `selectedPages` to identify documents with blank pages.
2. Read `pages[].page` and `pages[].text`. Use the SKU, document index and page number together. For this sample, page 1 of document 1 and page 1 of document 2 share the same SKU.
3. Download the ZIP for the matching TXT, Markdown and JSON files. For multi-part output, get every archive in `SUMMARY.parts`.

## Select part of a manual

For an existing dataset, replace the sample with the input below and adjust the dataset ID and field paths. The range includes pages 3 through 8.

```json
{
  "datasetId": "YOUR_DATASET_ID",
  "skuField": "product.sku",
  "urlField": "product.manuals",
  "fromPage": 3,
  "toPage": 8
}
```

Use direct HTTPS PDF links. Each file can be up to 10 MiB, with up to 50 selected pages and 250,000 extracted characters. Process up to 200 links per run. Password-protected files are unsupported. A `no_text_layer` result means the selection had no usable letters or digits. Check whether the pages are scans before retrying.

[Keep original PDFs by SKU](../dataset-to-zip/README.md) · [Remove duplicate catalog rows](../dataset-merge-dedup/README.md)

---

[Client setup and billing](../../README.md) · [More examples](../../guides/more-recipes.md) · [Lei Wang Labs](https://apify.com/leiwanglabs)

[Use this Actor in a recurring catalog workflow](../../n8n/business/README.md) · [Local test results](../../n8n/business/RESULTS.md)
