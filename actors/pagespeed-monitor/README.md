# Bulk PageSpeed Insights and Lighthouse monitoring

Did a release slow down the mobile checkout? Measure a public page with Google PageSpeed Insights, compare repeat checks and use the repair queue to decide which page to investigate first. No Google API key is required.

[Check two pages on both devices](../../guides/device-comparison.md) · [Get the n8n workflow](../../n8n/pagespeed-devices.json) · [Import instructions](../../n8n/README.md)

**[Open on Apify](https://apify.com/leiwanglabs/bulk-pagespeed-monitor?utm_source=github&utm_medium=guide&utm_campaign=pagespeed)** · [Sample JSON](../../examples/pagespeed.json) · [All five guides](../../README.md)

**$3 per 1,000 successful page-device checks**. One successful mobile check costs **$0.003**. Setting `device` to `both` creates two checks per page, or **$0.006** when both succeed.

## Try the sample

```json
{
  "urls": [
    "https://example.com/"
  ],
  "device": "mobile",
  "maxPages": 1
}
```

Preview the input offline from the repository root with `python3 examples/try_example.py pagespeed`. For a live run, paste the JSON into the Actor's input editor, check the current price and set a spending limit. Use only data you have permission to process.

## Read a release check

| Where | Look for | Decision |
| --- | --- | --- |
| Dataset | `performanceScore`, `lcpMs`, `tbtMs`, `cls` | Compare the same page on the same device. |
| Key-value store → `SUMMARY` | `repairQueue`, coverage and failures | Check which URLs need another look and which were skipped. |
| Site report → `REPORT` | Ranked fixes and paired changes | Open the HTML report locally to review the affected pages. |

For a release comparison, use the [before-and-after input](../../guides/pagespeed.md) with history enabled. Run it before the change and again within seven days. Keep the watch ID, URL, device, rules and Lighthouse version the same. Let each run finish before starting another.

For example, a score of 92 falling to 81 gives a `scoreDelta` of −11. That crosses a 10-point drop threshold even though the score still clears 80. Check for `comparison` equal to `paired` before interpreting the delta. A first run establishes a baseline.

## Expand to a sitemap

Replace `urls` with `sitemapUrl` pointing to a same-host XML sitemap. Start with a small `maxPages`. The limit is 100 page-device checks, including up to 50 pages with both devices. Google receives page URLs. Omit credentials, query strings and private addresses. Lighthouse measures lab conditions, so repeat surprising results.

[Compare devices in n8n](../../n8n/pagespeed-devices.json) · [Review a release in n8n](../../n8n/pagespeed-release.json) · [Import instructions](../../n8n/README.md)

---

[Client setup and billing](../../README.md) · [More examples](../../guides/more-recipes.md) · [Lei Wang Labs](https://apify.com/leiwanglabs)

[Use this Actor in a recurring catalog workflow](../../n8n/business/README.md) · [Local test results](../../n8n/business/RESULTS.md)
