# AI workflows

# Building a Reliable AI Workflow for Data Extraction

I design my AI workflow to handle unstructured documents, and here's how I do it.

## Ingestion
I watch a network folder with the **Watchdog** Python library. Every new file triggers a handler that moves the file to a processing directory.

## Conversion
For PDF files I run **Poppler**’s `pdf2image` command, converting each page to a 300 dpi PNG. The command outputs a list of image paths that I feed directly to the OCR step.

## OCR
I invoke **Tesseract 5** via the `pytesseract` wrapper. I set the language to `eng` and enable the `--psm 6` page segmentation mode. The average OCR time per page is about 0.45 seconds on my setup.

## Parsing
The extracted text passes to a **spaCy** pipeline with the `en_core_web_sm` model. I use the `ner` component to identify dates, names, and amounts, then write the structured records to a **SQLite** database with indexes on `document_id` and `entity_type`.

## Storage and Trigger
Each record includes a timestamp, the original file name, and the extracted fields. When a document contains more than 500 entities, I fire a REST request to a summarization model hosted on **Amazon SageMaker**. The request payload contains the first 2 KB of text, and I receive a concise summary within 2 seconds.

## Performance Numbers
On a 16‑core AMD Ryzen 9 workstation with 64 GB RAM, the entire pipeline processes roughly **3,000 pages per hour** while staying under a 30‑second latency budget for a typical batch. Memory usage peaks at 7.8 GB, leaving headroom for other tasks.

## Honest Limitation
The main trade‑off is OCR accuracy versus speed: using higher DPI images improves character recognition but increases processing time by up to 35 %. To keep latency acceptable I cap the batch size at 500 pages, which means occasional documents wait longer for their turn in the queue.
