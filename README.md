# Bulk PageSpeed checks and dataset downloads with Apify

Check whether a release slowed down your site, or turn a product feed into ZIP folders organized by SKU. These examples use public Apify Actors maintained by [Lei Wang Labs](https://apify.com/leiwanglabs). Preview everything locally without an account.

| Start here | What you get | Example Actor fee |
| --- | --- | ---: |
| [Check one mobile page](guides/pagespeed.md) | Lighthouse scores, a repair queue and an HTML report | $0.003 |
| [Download two PDFs to ZIP](guides/dataset-to-zip.md) | A product folder, original files and a CSV manifest | $0.006 |

Fees assume the samples succeed at the listed prices. Live runs can consume Apify credit. Upstream scraping and storage access may cost extra. Check the current price on each Store page.

## Use n8n

[Import one of four manual workflows](n8n/README.md) to compare devices, check a release, download direct links or archive a completed Apify dataset. The ZIP workflows fetch every archive part. No credentials are bundled.

## Try it without writing code

1. Open [PageSpeed Insights Monitor](https://apify.com/leiwanglabs/bulk-pagespeed-monitor?utm_source=github&utm_medium=readme&utm_campaign=pagespeed) or [Dataset to ZIP](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=readme&utm_campaign=dataset_zip).
2. Paste the [page input](examples/pagespeed.json) or [file input](examples/download.json) into the JSON editor. Replace sample links with public URLs you have permission to use.
3. Review the price and set a maximum charge. Start only when you want a live run. Open **Output** after it finishes.

## Preview locally

From the repository root, pick either Python 3 or Node.js 20+. These commands read local JSON and make no requests.

```sh
python3 examples/try_example.py pagespeed
node examples/try_example.mjs download
```

Both clients accept `pagespeed` and `download`. The Python client also accepts `deduplicate`, `pdf` and `resize`. See [three more recipes](guides/more-recipes.md).

## Make a live call

**Each command below starts a separate, billable run.** Choose one. Set `APIFY_TOKEN` through your environment or secret manager. Never put it in a JSON file, URL, screenshot or issue. No Google API key is required.

Python waits for the result. Install the SDK in a virtual environment first.

```sh
python3 -m pip install apify-client==2.5.1
python3 examples/try_example.py pagespeed --run
```

Node.js submits the job and returns a Console link. Follow it to monitor progress and open your output.

```sh
node examples/try_example.mjs download --run
```

Both clients request a **$0.01 maximum Actor charge per run**. This covers the small examples. A larger input may only be partially processed. If a request times out, check your runs in Console before trying again. [Apify run API](https://docs.apify.com/api/v2/actors-runs-post)

## Troubleshooting

Use direct public links without secrets or signed query strings. PageSpeed sends the URL to Google. Apify can retain inputs and output, so keep your storage private. For help with a recipe, open a GitHub issue using fictional data. For run-specific support, use the relevant Actor's Issues tab and omit private data.
