# Same Lighthouse score, different load times

We ran paired mobile and desktop PageSpeed checks on two public pages on December 28, 2026. Lighthouse 13.9.0 gave all four checks a performance score of 100. The Largest Contentful Paint timings still differed.

| Page | Mobile LCP | Desktop LCP |
| --- | --- | --- |
| example.com | 944 ms | 255 ms |
| books.toscrape.com | 1,452 ms | 391 ms |

## Compare like with like

These are individual lab observations. They cannot establish field performance or prove that a release changed either site. Keep the URL and device fixed for a release comparison. Repeat the test before investigating a one-off difference.

[Compare a release](https://lei-wang-labs.edgedaster19.chatgpt.site/field-notes/pagespeed-release/?utm_source=github&utm_medium=guide&utm_campaign=field_results) · [Get the n8n device workflow](../n8n/pagespeed-devices.json)

[Setup and billing](../n8n/README.md) · [All examples](../README.md)
