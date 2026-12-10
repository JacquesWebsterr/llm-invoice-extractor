# Automated Document & Log Extractor (n8n + LLM API)

Workflow architecture and Python validation helper for extracting structured tabular data from unstructured operational logs and PDF invoices.

## Pipeline Overview
1. **Ingestion:** Webhook or folder trigger in `n8n` receives raw text/PDF files.
2. **LLM Extraction:** Structured JSON output prompt extracts dates, item IDs, quantities, and totals via OpenAI / Claude / Qwen API.
3. **Validation:** Python script verifies numerical totals and flags discrepancies before writing to Excel / PostgreSQL.

## Stack
- n8n (self-hosted on Linux VPS)
- Python 3.10+
- OpenAI / Claude / Qwen API
