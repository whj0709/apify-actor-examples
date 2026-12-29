# Did a release slow down your site?

[PageSpeed & Lighthouse](../actors/pagespeed-monitor/README.md) · [All five guides](../README.md)

[Open the PageSpeed Actor](https://apify.com/leiwanglabs/bulk-pagespeed-monitor?utm_source=github&utm_medium=tutorial&utm_campaign=pagespeed) · [Single-page input](../examples/pagespeed.json) · [Client setup](../README.md)

## Check a page

Run the single-page example on a public URL you control. In the dataset, inspect `performanceScore`, `lcpMs`, `tbtMs` and `cls`. Open **Site report** for an ordered list of fixes. These are Lighthouse lab measurements. Repeat unusual results before drawing conclusions about real users.

## Compare two releases

Replace the example URL. Before deployment, run this input once. Within seven days, run it again after deployment. Use the same watch ID, URL, device, rules and Lighthouse version. Run one job at a time per watch.

```json
{
  "urls": ["https://example.com/"],
  "device": "mobile",
  "maxPages": 1,
  "enableHistory": true,
  "watchId": "homepage-release",
  "minimumPerformance": 80,
  "scoreDropThreshold": 10
}
```

The first accepted result establishes a baseline. On the second run look for `comparison: "paired"` and `scoreDelta`. For example, 92 becoming 81 is a drop of 11 points. That deserves review even though 81 still clears the minimum of 80. A missing comparison does not mean zero change. Check the version and prior sample before treating it as a pass.

## Expand carefully

Set `device` to `both` for separate mobile and desktop results. To check a sitemap, remove `urls` and supply a same-host public XML URL in `sitemapUrl`. Keep `maxPages` low initially. Query strings and private network URLs are blocked. The limit is 100 checks per run, or 50 pages with both devices.

Each successful URL and device pair costs $0.003. One mobile page tested twice costs $0.006 if both checks succeed. Ten pages on both devices cost $0.06 per run. A $0.01 cap cannot cover that larger batch. Check coverage before comparing reports.
