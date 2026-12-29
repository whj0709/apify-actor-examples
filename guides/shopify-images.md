# How to download Shopify product images or convert them to WebP

A store migration calls for an archive of the original photos. A faster storefront might need smaller copies. Start with the same product CSV for either job. If you need both, keep the originals before changing anything in your store.

## Try the example locally in your browser

1. Open the [free CSV image checker](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=github&utm_medium=readme&utm_campaign=catalog_images) and click **Load demo**. No sign-in is needed.
2. Look for **two product and image pairs**, **one duplicate** and **one flagged record**. The same photo belongs to both a product handle and a variant SKU. The repeated handle and URL count once. The last row lacks an identifier.
3. Switch between the two output modes and inspect the JSON preview. The preview leaves your product data in your browser. No images are downloaded or converted during this step.

[Get the four sample rows and expected report](../shopify/README.md). Use **Save row report (CSV)** to compare results without running an Actor.

## Prepare your export

Use a UTF-8 CSV up to 2 MiB. Keep a handle or SKU and an image column. The checker accepts these common pairs.

| Product identifier | Image URL |
| --- | --- |
| URL handle | Product image URL |
| Handle | Image Src |
| Variant SKU | Variant Image |
| SKU | Variant image URL |

Use public HTTPS links to files you have permission to process. Exclude private links, access tokens and signed URLs. Check flagged rows before saving. A valid-looking link can still point to an expired or inaccessible file.

## Pick the output

**[Dataset to ZIP](../actors/dataset-to-zip/README.md)** · Select **Back up originals as ZIP**. Use up to 500 links per batch and 3 MiB per file. After a run, download every ZIP listed in the summary. [Check all the paths](zip-audit.md) against the complete manifest.

**[Image Converter](../actors/image-converter/README.md)** · Select **Convert photos to WebP**. Use up to 200 links per batch and 5 MiB per photo. Compare inputBytes and outputBytes. Inspect a photo with fine text or a transparent background before using the rest.

## Start small

Choose **Save one photo JSON** for just the first image in the selected batch. Use **Save this JSON** only when you want the entire batch. For your first live test, use one permitted product photo. Paste the JSON into the corresponding Actor input on Apify, check the current price and set a spending limit. Running an Actor sends the submitted data to Apify and can incur charges. The checker never starts a run for you.

[Back to all examples](../README.md)
