# Batch resize and convert product images to WebP, JPEG or PNG

Prepare product photos for a storefront and check whether each conversion saved bytes. The ZIP keeps the product IDs, and the dataset records dimensions and file sizes.

[Compare 90 WebP conversions](../../guides/webp-product-images.md) · [Get the n8n workflow](../../n8n/image-webp.json) · [Import instructions](../../n8n/README.md)

**[Open on Apify](https://apify.com/leiwanglabs/bulk-image-optimizer-by-sku?utm_source=github&utm_medium=guide&utm_campaign=image_conversion)** · [Sample JSON](../../examples/resize.json) · [All five guides](../../README.md)

**$2 per 1,000 unique source images converted**. One successfully converted source image costs **$0.002**. Identical files reused across products count once within a run.

**Starting with a Shopify export?** [Check your CSV for free](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=github&utm_medium=readme&utm_campaign=catalog_images) and select **Convert photos to WebP**. Preview the JSON before running anything. [See both output options](../../guides/shopify-images.md).

## Try the sample

```json
{
  "items": [
    {
      "sku": "AF-1438",
      "url": "https://cdn-shop.adafruit.com/310x233/1438-00.jpg"
    }
  ],
  "format": "webp",
  "maxEdge": 800,
  "quality": 80
}
```

Preview the input offline from the repository root with `python3 examples/try_example.py resize`. For a live run, paste the JSON into the Actor's input editor, check the current price and set a spending limit. Use only data you have permission to process.

## Check the size change

A sample conversion of the linked JPEG produced these values. The publisher can replace the file, so compare your own output before choosing a format.

| Dimensions | Input | WebP | `savedPercent` |
| --- | ---: | ---: | ---: |
| 310 × 233 px | 13,101 bytes | 7,440 bytes | 43.21% |

The input is already smaller than the 800 px limit, so its dimensions stay the same. A negative `savedPercent` means the output grew. Check `inputBytes` and `outputBytes` before replacing originals.

## Choose a format

| Goal | `format` | What to expect |
| --- | --- | --- |
| Smaller product photos | `webp` | Try quality 80 first. Transparency is preserved. |
| JPEG marketplace uploads | `jpeg` | Transparent areas become white. |
| Lossless output after resize | `png` | Transparency is preserved. Quality has no effect. |

Set `maxEdge` between 32 and 4,096 pixels. The Actor preserves proportions, avoids upscaling and strips metadata. Use direct links to static JPEG, PNG, GIF or WebP files. Each source must fit within 5 MiB and 16 million pixels. Split batches over 200 links. Animated images and SVG are unsupported.

Open **Output → First ZIP if available** and look for `0001-AF-1438/`. For larger batches, download every part listed in `SUMMARY.parts`.

[Archive originals by SKU](../dataset-to-zip/README.md) · [Clean up the product feed first](../dataset-merge-dedup/README.md)

---

[Client setup and billing](../../README.md) · [More examples](../../guides/more-recipes.md) · [Lei Wang Labs](https://apify.com/leiwanglabs)

[Use this Actor in a recurring catalog workflow](../../n8n/business/README.md) · [Local test results](../../n8n/business/RESULTS.md)
