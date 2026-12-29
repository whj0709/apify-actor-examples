# Four n8n workflows for PageSpeed and product downloads

[PageSpeed & Lighthouse](../actors/pagespeed-monitor/README.md) · [Dataset to ZIP](../actors/dataset-to-zip/README.md) · [All five guides](../README.md)

Use the built-in n8n nodes to check a release or collect a product catalog. Each file is a separate, inactive workflow. No community node, Google key or subscription to another automation service is required. All four start manually.

| Workflow JSON | What to change in **Edit sample input** | What to open at the end |
| --- | --- | --- |
| [Compare mobile and desktop](pagespeed-devices.json) | One public page URL. Keep both devices and one page. | **Compare devices** returns two performance scores and mobile minus desktop. |
| [Review a release](pagespeed-release.json) | One public URL and a unique watch ID for this page. | **Review release** returns comparison status, score change and the next action. |
| [Download product files](zip-product-files.json) | Direct HTTPS image or PDF links grouped by SKU. | **Download every ZIP part** returns one binary item per archive. |
| [Archive an existing dataset](zip-from-dataset.json) | Your dataset ID and field paths. Clear any unrelated sample data. | **Inspect counts and list parts** shows saved files, failures and budget skips. Download every binary item in the last node. |

## Import one file

1. Open the JSON file linked above and choose **Download raw file**. In n8n, create a blank workflow and import the JSON from your computer. The menu may say **Import from File** or **Import JSON**. [n8n import instructions](https://docs.n8n.io/workflows/export-import/)
2. In **Edit sample input**, check all URLs and replace the sample data as needed. Do not include private URLs, passwords, signed links or tokens.
3. Create a single **Header Auth** credential in n8n. Set the header name to `Authorization`. In the credential value enter `Bearer ` followed by your own Apify token, with one space. If your setup supports domain restrictions, allow only `api.apify.com`.
4. Assign that credential to **every HTTP Request node**, including **Wait for existing run**. The PageSpeed workflows have three HTTP nodes each. The ZIP workflows have four each. Credentials are deliberately omitted from these files.
5. Review **Start one Actor run** and the linked Store price. **Execute workflow** starts a live, metered run. Importing the workflow does not start it. Leave schedules off while you test.

## PageSpeed examples

- **Compare devices** costs $0.006 for both successful checks. A negative difference means mobile scored lower. An incomplete result has no numeric difference. Check coverage before comparing.
- **Review a release** costs $0.003 for one successful mobile check. Run once before deployment, then again within seven days with the same URL, device, watch ID and rules. Only comparable Lighthouse versions produce a paired result. Do not overlap runs for the same watch.
- Use `baseline`, `unpaired` or `no_result` as a signal to investigate missing comparisons. A paired result can be `regression`, `review` or `clear`. The Actor checks lab metrics and category scores, so an unchanged performance score alone does not guarantee a clear result.

[PageSpeed guide](../guides/pagespeed.md) · [Actor and current price](https://apify.com/leiwanglabs/bulk-pagespeed-monitor?utm_source=github&utm_medium=n8n&utm_campaign=pagespeed)

## ZIP examples

Each unique file saved in one run costs $0.003. For the two sample PDFs, that is $0.006 if both succeed. Each file must be at most 3 MiB. Use direct links, not storefront pages. Review the source permissions before downloading.

For a dataset row shaped like the example below, set `skuField` to `product.id` and `urlField` to `product.images`. Choose a **small, completed** dataset you can access. The placeholder ID is rejected locally before the start request.

```json
{
  "product": {
    "id": "AF-1438",
    "images": ["https://cdn-shop.adafruit.com/310x233/1438-00.jpg"]
  }
}
```

The URL illustrates the field structure. Supply your own downloadable file. If you already have a dataset ID in n8n, map it into **Edit sample input** and pass exactly one input item per batch. Multiple incoming items could start multiple runs.

Check **Inspect counts and list parts** first. If `skippedForBudget` is positive, the batch is partial. In **Download every ZIP part**, choose **Binary** for each item and save the file. Extract all parts into one folder. If there is no archive, inspect `failed.csv` and the run's default dataset. Protect the files and execution history in n8n.

[ZIP guide](../guides/dataset-to-zip.md) · [Actor and current price](https://apify.com/leiwanglabs/dataset-to-zip-by-sku?utm_source=github&utm_medium=n8n&utm_campaign=dataset_zip)

## Spending and retry behavior

Each workflow requests `maxTotalChargeUsd=0.01` for one Actor run. This covers up to three unique saved files at the sample price. Upstream Actors and storage access can carry separate charges. For a larger batch, review the input size, machine memory, n8n binary storage and the price before raising the cap.

The start request waits up to 60 seconds. A pending job is checked up to three more times by run ID. The polling branch never submits another start request. Timeouts and failures do not cancel the remote job. Check Apify Console before retrying. A new manual execution is a new run.

## Test scope

Imported into n8n 2.50.20. Executed copies against a local HTTP fixture in a container without external network access. The test harness supplied a dummy credential, a sample dataset ID and local API URLs. No live Actor was called during these tests.
