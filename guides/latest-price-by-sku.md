# Which price survives when two feeds share a SKU?

A product feed lists A-01 at 11. The next feed lists it at 13. In this three-row test, we used the update date to decide which record to keep. The duplicate audit shows exactly why one row disappeared.

| Input row | SKU | Price | Updated | Decision |
| --- | --- | --- | --- | --- |
| 1 | A-01 | 11 | Oct 1 | Duplicate |
| 2 | B-02 | 24 | Oct 1 | Keep |
| 3 | A-01 | 13 | Oct 2 | Keep |

## Reproduce the decision

In [Merge Datasets](https://lei-wang-labs.edgedaster19.chatgpt.site/tools/merge-datasets/?utm_source=github&utm_medium=guide&utm_campaign=field_results), set **keyFields** to a list containing **sku**, choose **latest** and use **updatedAt** as the date field. The included JSON uses ISO dates for October 2026. The sample is synthetic and runs on three inline records, so there are no upstream datasets to prepare.

Our local run with v0.1.0 returned two rows. A-01 kept 13 and B-02 kept 24. The audit mapped input row 1 to winning row 3. A-01 won on date. A later discount would also win, even if the price were lower.

## Check before importing

Open audit.csv and look for missing keys, invalid dates and conflicts. Reconcile the row counts against clean.csv. If two suppliers can use the same SKU for different products, include the supplier in your key before merging. The n8n example expects one price per SKU and needs adjustment for a composite key.

[Import the latest-price workflow](../n8n/latest-price.json)

[Setup and billing](../n8n/README.md) · [All examples](../README.md)
