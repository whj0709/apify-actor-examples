# All 10 PDFs opened. Why did one page have no text?

In a local test of PDF Text Extractor v0.1.0, we processed 10 public Arduino technical PDFs covering five boards. All 10 files produced output. **31 of the 32 selected pages** had extractable text.

## Look at pages before indexing documents

The last PDF was two pages long. Its first page yielded no text and the second yielded 186 characters. If you only check for a successful document, that missing page is easy to overlook. The result alone cannot tell you whether a page was blank, contained a drawing or needed OCR.

| Check | Observed |
| --- | --- |
| Documents with output | 10 of 10 |
| Pages with text | 31 of 32 |
| Extracted characters | 71,142 |
| Pages to review | 1 |

## Preserve the reference

For each document, compare **selectedPages** with **textPages**. Expand the pages list and keep the run, row, file index and page number together. Several files can have the same SKU and each can have a page one. Keep those identifiers with each search result so the reader can find the source again.

Our test verified the ZIP and the text-file checksums. Each document had TXT, Markdown and JSON outputs. Page coverage measures whether text exists. It cannot certify reading order, table structure or transcription accuracy.

## Try a short sample

The [PDF example](https://lei-wang-labs.edgedaster19.chatgpt.site/tools/pdf-text-extractor/?utm_source=github&utm_medium=guide&utm_campaign=field_results) selects two pages per file. The full test above covered all 32 pages. Use PDFs you can legally process. For an image-only scan, route the document to a separate OCR step.

[Get the page-level n8n workflow](../n8n/pdf-pages.json)

[Setup and billing](../n8n/README.md) · [All examples](../README.md)
