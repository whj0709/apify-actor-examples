# What happened when two suppliers reused the same SKU?

The sample represents a fictional purchasing team. North and East both use P00. Grouping by SKU alone would lose an offer. Grouping by supplier and SKU kept both, including North’s updated USD 12.00 and East’s USD 12.01. Their old prices were USD 13.00 and USD 13.50. We did not compare currencies or assume that a missing item was discontinued.

| Input | Result of the local test |
| --- | --- |
| 13 fictional quotes in two files, 3 previous records | 11 current offers, 2 superseded rows, 8 new, 2 changed, 1 unchanged |
| 9 new or changed public PDF links | 18 selected pages, 17 with text. East__P04 page 1 needs review |
| 8 changed or new photo links passed forward | 8 backed up and 8 converted, 94,498 source bytes and 60,360 output bytes |
| Separate 90-photo delivery | 90 original placements in 2 ZIPs and 90 decoded WebP copies, 89 distinct inputs by content |
| 4 release rows | 3 unique URLs. Two needed checks, giving 4 historical mobile and desktop results |
| Unchanged supplier and release snapshots | No second Actor request in either test |

The larger image batch used 6,603,456 JPEG bytes and 3,847,568 WebP bytes across the same 90 positions, a 41.73% reduction. The maximum edge was 800 pixels and quality was 80. Resizing contributed to the result. These numbers do not predict storefront performance. Compare an actual label, logo and transparency before replacing files.

## How the test worked

We replayed previously downloaded product photos from Adafruit and PDF files from Arduino through the local processors for merge, download packaging, PDF text extraction and conversion. We checked archive integrity, SHA-256 and WebP decoding. Sample identifiers, prices and the pairings between media and suppliers are invented. No third-party files are included in the bundle.

n8n ran locally with external networking disabled. A loopback service checked the exact request bodies and returned processor outputs. For PageSpeed we used an earlier two-URL result, without requesting a new Google measurement. The directory includes a three-photo starter file. The larger 90-photo archive was a separate test. Live Apify credentials, network downloads, production billing and a customer schedule were outside this test.

## What a comparable paid run would cost

Using the listed Actor rates, 11 delivered offers and 9 successful documents would cost $0.02975. Sending the eight changed photos through both image steps adds $0.04 if all eight are unique. The separate large batch would cost $0.445 for 89 unique originals and 89 unique conversions. The release example would cost $0.01275 for three delivered URL rows and four successful device checks. These are illustrative Actor event fees in USD, before any additional platform, storage or orchestration costs. We made no billable cloud calls in this test.

[Run a preview](https://github.com/whj0709/apify-actor-examples/tree/main/n8n/business) · [Describe a recurring catalog job](https://github.com/whj0709/apify-actor-examples/issues/new?template=catalog.yml)
