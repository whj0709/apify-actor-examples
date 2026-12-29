# Weekly catalog operations with n8n and Apify

A buyer receives updated supplier quotes on Monday. Two vendors use the same SKU. One changes the price, another sends a new manual and a third shares photos across variants. These three independent workflows help a team review those changes before touching a store.

[Free sample bundle](https://github.com/whj0709/apify-actor-examples/releases/download/v1.4.0/catalog-workflows.zip) · [Field notes and cost examples](https://lei-wang-labs.edgedaster19.chatgpt.site/business/catalog-operations/?utm_source=bizkit) · [Share a recurring use case](https://github.com/whj0709/apify-actor-examples/issues/new?template=catalog.yml)

| Import one JSON file | First step | Second step | What your team gets |
|---|---|---|---|
| [suppliers.json](suppliers.json) | [Merge](https://apify.com/leiwanglabs/dataset-merge-diff-by-key) on supplier + SKU | [PDF](https://apify.com/leiwanglabs/batch-pdf-text-by-page) for new or changed document links | Full snapshot, price differences, pages 1–2 and a photo queue |
| [images.json](images.json) | [ZIP](https://apify.com/leiwanglabs/dataset-to-zip-by-sku) for originals | [WebP](https://apify.com/leiwanglabs/bulk-image-optimizer-by-sku) for saved photos | Archive parts, paths, source hash checks and byte savings |
| [release.json](release.json) | [Merge](https://apify.com/leiwanglabs/dataset-merge-diff-by-key) revisions by URL | [PageSpeed](https://apify.com/leiwanglabs/bulk-pagespeed-monitor) on new or changed URLs | Mobile and desktop scores with a review list |

## Try a preview without Apify

1. Download the bundle, unzip it and import **one** workflow JSON into your own n8n instance. [How to import a workflow](https://docs.n8n.io/workflows/export-import/).
2. Leave both switches off and start manually. **Free preview** validates the input and shows the proposed first request, distinct keys and spending limits. There are no Apify requests in preview. Your n8n host may store execution data or charge for executions.
3. Compare your preview with the [sample results](RESULTS.md). Preview does not run the processors. The sample combines fictional quotes and unrelated public test links for demonstration. It makes no claims about suppliers or products.

Use a trusted n8n instance. Keep confidential prices, customer data, credentials, private links and signed URLs out of samples, public issues and unapproved services. Only use URLs you are allowed to process. Neither workflow files nor the optional CSV adapter contain credentials.

## Bring a CSV from your team

The optional Python 3.9+ adapter formats local UTF-8 CSV files. It reads only the listed files, has no external dependencies and makes no network requests. From this folder run one command at a time.

```sh
python3 make_batch.py suppliers sample/north.csv sample/partners.csv --previous sample/suppliers-previous.csv > batch.json
python3 make_batch.py images sample/images.csv > images-input.json
python3 make_batch.py release sample/pages.csv --previous sample/release-previous.csv > release-input.json
```

Paste the resulting object in **Edit sample batch** in the matching workflow. Use the sample headers exactly. For a first delivery, omit the previous file. The default is an empty baseline. Keep inputs and generated files private.

- **Supplier feeds.** Each file uses supplier, sku, currency, priceMinor, updatedAt, imageUrl and pdfUrl. Minor units are integers, so 1250 means USD 12.50 for USD. Use YYYY-MM-DD. Keep SKU and supplier as text with 1–40 ASCII letters, digits, dots, underscores or hyphens. Start with a letter or digit. Reserve double underscores for joining supplier and SKU. Resolve tied dates first. Blank image or document fields are allowed.
- **Image batch.** Use sku and url, one row per placement. Remove repeated pairs. A shared photo can belong to two SKUs. Use permanent, public HTTPS links with a slash after the hostname. Only an optional numeric v query is supported. Check the ZIP limit of 3 MiB per file and the default 64 MiB accepted-file budget. Split larger deliveries.
- **Release checks.** Use url, revision and updatedAt. Supply canonical public HTTPS URLs without queries and stable revision labels. Up to 10 unique pages per batch. A timestamp alone does not count as a revision. Google receives tested URLs.

## Enable paid processing only after review

Lei Wang Labs maintains the paid Actors. Importing the examples never schedules a job. The code has two switches so an incoming data file alone cannot start billing on an untouched template.

1. In your own n8n credential manager create Header Auth for Apify using the header name Authorization and a Bearer token. Restrict it to api.apify.com where supported. Assign the credential to all six HTTP nodes. Never put it in a URL, sample input or workflow JSON.
2. Inspect both start nodes. Keep their per-run maximum charges in place. Verify current Store pricing and keep the first test small. Every execution has a new budget.
3. Only when you intend to run, change the first **approved** declaration in **Validate batch** to true and set **live** to true on your reviewed input. Leave both false while rehearsing. Submitting a live batch sends the selected data to Apify. In the supplier and release workflows the prior snapshot stays in n8n.
4. Inspect **Review batch** or **Skip second run**. Use the run links to retrieve all ZIP parts and manifests. The workflow does not overwrite a store. If a poll times out, check the existing run before restarting. An Actor may still finish and incur fees.

| Workflow | First Actor maximum | Second Actor maximum | Combined per execution |
|---|---:|---:|---:|
| Supplier review | $0.03 | $0.30 | $0.33 |
| Image delivery | $0.30 | $0.20 | $0.50 |
| Release check | $0.03 | $0.06 | $0.09 |

These are configured Actor limits in USD. Separate platform, hosting and storage costs may apply. Each input list accepts up to 100 rows. Split larger catalogs into stable groups, keeping all rows for the same key together.

## Repeat next week

The files start manually. To reuse a flow from another workflow, duplicate it, remove Start manually and Edit sample batch, then connect an Execute Sub-workflow Trigger set to accept all data directly to Validate batch. Pass one batch object from a trusted parent. Test this wiring in preview before enabling paid calls. Feed a completed export through [Extract From File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.extractfromfile/) and map fields to the same types as the sample. Keep live approval in the parent configuration, away from supplier-controlled data. Restrict callers to trusted workflows. Only enable a [schedule](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) after testing approvals and cumulative spend.

- Save the complete approved **snapshot** from either final branch in private storage. Pass it as **previous** next time. Keep the last good snapshot when a delivery fails, looks incomplete or has open issues. The templates never delete products. Unseen previous keys require a human check.
- The supplier workflow compares prices, currency and file links. It avoids cross-currency subtraction. A new or changed PDF URL triggers extraction of at most two pages. A replacement at an unchanged URL needs a versioned link or a separate check. A blank page needs review. There is no OCR.
- When **imageJob.items** has entries, pass that object to the image workflow as one input. It defaults to preview. Only new or changed photo URLs are included. A standalone image batch always processes all supplied pairs. Review failures before advancing a baseline.
- The converter fetches the original URLs again. If bytes changed after backup the file goes to review. Keep originals until you have inspected image quality. A smaller output alone does not establish quality.
- The release workflow compares revision labels. It flags absent scores, missing device results, scores below 90 and non-OK decisions. These are lab checks. Keep your own release history for trend analysis.

[Report a repeat task or missing input format](https://github.com/whj0709/apify-actor-examples/issues/new?template=catalog.yml) with an approximate volume and frequency. This is a public form. Do not post company or customer details, real exports or tokens.
