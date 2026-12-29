# How much space did WebP save on 90 product photos?

Our 90 JPEG files took 6,603,456 bytes. After conversion, the WebP files took 3,847,568 bytes. Keeping the same 90 catalog positions saved **2,755,888 bytes, or 41.73%**. The median saving per photo was 40.55%.

## What changed in the images?

We used a maximum edge of 800 pixels and WebP quality 80. Half of the images were resized. The rest kept their dimensions. You can see the difference in two rows from the test.

| Input | Output | Before | After | Saved |
| --- | --- | --- | --- | --- |
| 310 × 233 | 310 × 233 | 13,101 B | 7,440 B | 43.21% |
| 970 × 728 | 800 × 600 | 291,802 B | 188,736 B | 35.32% |

Both the file format and the pixel count can change file size. To measure the effect of encoding alone, repeat the test at the original dimensions. Even the smallest saving in this batch was 22.65%. Other catalogs may include images that get larger.

## How we checked the output

This local test used Image Converter v0.1.0 and product photos from Adafruit. One source was repeated. We counted each delivered file path once, including both placements of the repeated photo. The totals exclude ZIP overhead. We verified the archive, compared all 90 output file hashes with the manifest and checked each WebP signature.

For your own batch, divide the total output bytes by total input bytes and subtract that ratio from one. A simple average of the row percentages gives a small thumbnail the same weight as a large photo.

## Try one SKU before converting a catalog

Use the [free CSV checker](https://lei-wang-labs.edgedaster19.chatgpt.site/csv-checker/?utm_source=github&utm_medium=guide&utm_campaign=field_results) and choose **Convert photos to WebP**. Start with an image that has small printed text. Check it at the size your store displays and on a high-density screen. Keep your original and compare sharp edges and labels before publishing. This test measured bytes and dimensions. It did not score visual quality or page speed.

[Open Image Converter](https://lei-wang-labs.edgedaster19.chatgpt.site/tools/image-converter/?utm_source=github&utm_medium=guide&utm_campaign=field_results) · [Get the n8n workflow](../n8n/image-webp.json) · [Back up original images](https://lei-wang-labs.edgedaster19.chatgpt.site/tools/dataset-to-zip/?utm_source=github&utm_medium=guide&utm_campaign=field_results)

[Setup and billing](../n8n/README.md) · [All examples](../README.md)
