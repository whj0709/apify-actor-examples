# Shopify image backup and WebP batch checklist

Preparing a catalog migration? Keep the export, the original files and resized copies separate. A product CSV contains image links. They can stop working when the source store changes.

| Goal | Free browser preview | What you should see |
|---|---|---|
| [Archive product images by handle or SKU](https://lei-wang-labs.edgedaster19.chatgpt.site/shopify/download-product-images/?utm_source=shopkit) | [Open ZIP demo](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?mode=zip&demo=1&utm_source=shopkit#results) | Two folders to prepare, one shared URL |
| [Resize and convert photos to WebP](https://lei-wang-labs.edgedaster19.chatgpt.site/shopify/convert-product-images-to-webp/?utm_source=shopkit) | [Open WebP demo](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?mode=webp&demo=1&utm_source=shopkit#results) | The same placements, maximum edge 800 px and quality 80 |

## Rehearse with four rows

Open [product-images.csv](product-images.csv) as text or choose it in the [free CSV checker](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=shopkit). Click **Save row report (CSV)**. Compare the result with [expected-report.csv](expected-report.csv). No Apify account is needed. These are illustrative rows for checking locally. The final URL is intentionally unusable.

- Record 2 keeps a product photo under the handle `board`.
- Record 3 repeats the same handle and URL, so it adds nothing.
- Record 4 assigns the same image to variant `AF-1438`. Keep that placement.
- Record 5 has no identifier. Check the source catalog instead of guessing the product.

Records count the header as 1 and skip empty rows. A quoted field can span several lines. A flagged row can still contain another usable image. Review the counts before exporting.

## Check your own catalog

1. [Export the product CSV from Shopify](https://help.shopify.com/en/manual/products/import-export/export-products). Keep a separate untouched copy. Use UTF-8, up to 2 MiB per check. Preserve the identifiers as text, including leading zeros.
2. Fix missing IDs and review repeated pairs. A product image prefers a handle, while a variant image prefers a SKU. The checker does not fetch links or verify file availability.
3. Choose **Save one photo JSON**. Inspect the first pair in the selected batch. Only submit public links you have permission to process. Never use access tokens, signed URLs or customer data.
4. For an optional paid run, paste the JSON into the corresponding Apify example and set a maximum charge. A new run starts a fresh deduplication count.
5. For a backup, reconcile every ZIP part against the full manifest. For WebP, compare file sizes for the same successful positions and inspect small text and transparent areas. Keep the originals. Nothing here updates Shopify automatically.

## Optional Apify processing

Lei Wang Labs maintains both paid Actors. The browser checker and these sample files are free. At the listed rates, 100 unique successes in a single run cost $0.30 for [Dataset to ZIP](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=kit&utm_campaign=shopify_backup) or $0.20 for [Image Converter](https://apify.com/leiwanglabs/bulk-image-optimizer-by-sku?utm_source=github&utm_medium=kit&utm_campaign=shopify_webp) in Actor fees. Verify current prices and size limits before running.

[See the 100-file ZIP test](https://lei-wang-labs.edgedaster19.chatgpt.site/field-notes/zip-audit/?utm_source=shopkit) · [See 90 photo measurements](https://lei-wang-labs.edgedaster19.chatgpt.site/field-notes/webp-product-images/?utm_source=shopkit) · [Optional n8n workflows](https://github.com/whj0709/apify-actor-examples/tree/main/n8n)
