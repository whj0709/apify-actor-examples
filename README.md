# Lei Wang Labs · Apify Actor examples

Check website performance, turn a product feed into a ZIP or prepare files for a catalog. Each guide includes a small JSON input, what to look for in the output and how the Actor counts a billable result.

[Download the examples and workflows](https://github.com/whj0709/apify-actor-examples/archive/refs/heads/main.zip) · [Browse the Apify Store](https://apify.com/leiwanglabs) · [Set up n8n](n8n/README.md)

[Field test · How we verified 100 product files across three ZIPs](guides/zip-audit.md) · [Try three catalog checks offline](guides/more-recipes.md#try-three-output-checks-offline)

## Run a weekly catalog handoff

Two suppliers can use the same SKU. Keep both offers, flag price changes and prepare only revised images and manuals. [Download three n8n workflows and sample CSVs](https://github.com/whj0709/apify-actor-examples/releases/download/v1.4.0/catalog-workflows.zip). Start in preview without calling Apify.

| Weekly job | Local test result | Setup |
|---|---|---|
| Review supplier quotes | 13 rows became 11 offers, 9 revised or new PDFs checked | [Supplier review](n8n/business/README.md) |
| Deliver originals and WebP files | 90 positions verified across two original ZIPs, 41.73% fewer bytes after conversion and resizing | [Photo delivery](n8n/business/README.md) |
| Check a storefront release | 2 changed or new pages matched to 4 archived device checks | [Release review](n8n/business/README.md) |

[See what we tested locally](n8n/business/RESULTS.md) · [Estimate Actor fees](https://lei-wang-labs.edgedaster19.chatgpt.site/business/catalog-operations/?utm_source=bizrepo) · [Suggest a recurring job](https://github.com/whj0709/apify-actor-examples/issues/new?template=catalog.yml)

## Start with a Shopify product CSV

[Download the Shopify sample kit](https://github.com/whj0709/apify-actor-examples/releases/download/v1.3.0/shopify-image-check.zip) · [Check your CSV for free](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=shoprepo) · [See the expected report](shopify/README.md)

| Job | Try four sample rows, no login | Before you change the catalog |
| --- | --- | --- |
| [Download product images by SKU](https://lei-wang-labs.edgedaster19.chatgpt.site/shopify/download-product-images/?utm_source=shoprepo) | [Try the ZIP preview](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?mode=zip&demo=1&utm_source=shoprepo#results) | Match every original to a path in the archive. |
| [Convert Shopify images to WebP](https://lei-wang-labs.edgedaster19.chatgpt.site/shopify/convert-product-images-to-webp/?utm_source=shoprepo) | [Try the WebP preview](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?mode=webp&demo=1&utm_source=shoprepo#results) | Compare bytes, zoom and text on one photo first. |

The checker runs in your browser. Save a free row report or prepare a one-photo JSON input. Running either Actor on Apify can incur charges.

[Walk through both options](guides/shopify-images.md) · [See how we checked 100 files](guides/zip-audit.md)

## What we measured

- [90 photos converted to WebP](guides/webp-product-images.md) · Compare byte savings with and without resizing.
- [10 technical PDFs](guides/pdf-page-coverage.md) · Find the one page that returned no text.
- [Two prices for the same SKU](guides/latest-price-by-sku.md) · Trace the winning record in the audit file.
- [Mobile and desktop Lighthouse checks](guides/device-comparison.md) · Compare load times when both scores are 100.

## Choose a task

| I want to… | English guide | What I get | Apify Store |
| --- | --- | --- | --- |
| Check a release on mobile and desktop | [PageSpeed & Lighthouse](actors/pagespeed-monitor/README.md) | Scores, changes and a ranked HTML report | [Open Actor](https://apify.com/leiwanglabs/bulk-pagespeed-monitor?utm_source=github&utm_medium=readme&utm_campaign=pagespeed) |
| Collect product images and PDFs by SKU | [Dataset to ZIP](actors/dataset-to-zip/README.md) | Original files in ZIPs and a CSV manifest | [Open Actor](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=readme&utm_campaign=dataset_zip) |
| Keep the latest price per SKU | [Merge & deduplicate](actors/dataset-merge-dedup/README.md) | Clean rows, a duplicate audit and a change feed | [Open Actor](https://apify.com/leiwanglabs/dataset-merge-diff-by-key?utm_source=github&utm_medium=readme&utm_campaign=deduplicate) |
| Index manuals with page references | [PDF text extraction](actors/pdf-text-extractor/README.md) | TXT, Markdown and page-level JSON | [Open Actor](https://apify.com/leiwanglabs/batch-pdf-text-by-page?utm_source=github&utm_medium=readme&utm_campaign=pdf_text) |
| Resize catalog photos for a storefront | [Image conversion](actors/image-converter/README.md) | WebP, JPEG or PNG files and size comparisons | [Open Actor](https://apify.com/leiwanglabs/bulk-image-optimizer-by-sku?utm_source=github&utm_medium=readme&utm_campaign=image_conversion) |

**New to Apify?** Try the [three-row price example](actors/dataset-merge-dedup/README.md). You can check the expected result by eye, with no dataset or external files to prepare. Copy the JSON into the Actor's input editor, review the current price and set a maximum charge before starting a live run.

## Preview an input for free

Download and extract the examples above, or clone the repository. From its root directory, run any one of these commands with Python 3. Each prints the local input without a token, SDK or network request.

```sh
python3 examples/try_example.py pagespeed
python3 examples/try_example.py download
python3 examples/try_example.py deduplicate
python3 examples/try_example.py pdf
python3 examples/try_example.py resize
```

Prefer Node.js 20+? Run `node examples/try_example.mjs pagespeed` or `node examples/try_example.mjs download`. To edit an input, open its matching JSON file in [examples](examples/).

## Connect two steps

- **Release checks** · [Capture a baseline](guides/pagespeed.md) before deploying. Repeat the check with the same watch ID, then [review the change in n8n](n8n/pagespeed-release.json).
- **Product feeds** · [Keep one row per SKU](actors/dataset-merge-dedup/README.md), then [archive the files](guides/dataset-to-zip.md). Include the direct file URLs in your own feed. The three-row price sample contains prices only.
- **Document and image catalogs** · [Extract page text](actors/pdf-text-extractor/README.md) for search or [convert product photos](actors/image-converter/README.md) for display. Keep the original SKU to join the results back to your catalog.

[Seven manual n8n workflows](n8n/README.md) cover release checks, device comparison, two ZIP sources, WebP conversion, PDF indexing and price updates. Importing a workflow leaves it inactive. Review credentials and charges before execution.

## Run on Apify

**Live runs can use Apify credit.** Set `APIFY_TOKEN` through your environment or secret manager. The clients request a maximum Actor charge of **$0.01 per run**. Larger inputs may stop early. Review the current Store price and any separate upstream or storage charges.

Choose one client. The Python example waits for the run and prints a Console link. Install its SDK in a virtual environment.

```sh
python3 -m pip install apify-client==2.5.1
python3 examples/try_example.py pagespeed --run
```

The [Node.js client](examples/try_example.mjs) submits a job and prints a Console link immediately. This command starts its own run.

```sh
node examples/try_example.mjs download --run
```

If a request times out, check the Console before retrying. A second start can incur another charge. [Python client](examples/try_example.py) · [Apify run API](https://docs.apify.com/api/v2/actors-runs-post)

## Safe inputs and support

Use public resources you have permission to process. Google receives the page URLs for PageSpeed checks. Keep credentials, signed URLs and personal data out of inputs, logs and support requests. Apify can retain run inputs and output.

For example code, [open a GitHub issue](https://github.com/whj0709/apify-actor-examples/issues) with a fictional input and the expected result. For an Actor run, use that Actor's Issues tab and redact private details.
