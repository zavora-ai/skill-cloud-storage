# Cloud Storage Examples

## Example 1: "Upload the report and share a link"
```
upload_object(bucket: "reports", key: "2025/q1-revenue.pdf", content: pdf_bytes)
generate_presigned_url(bucket: "reports", key: "2025/q1-revenue.pdf", expires_in: 86400)
```
Response: "✅ Uploaded. Share link (valid 24h): https://s3.../reports/2025/q1-revenue.pdf?..."

## Example 2: "How much storage are we using?"
```
get_storage_usage() → {total: "45.2 GB", buckets: [{name: "uploads", size: "32 GB"}, {name: "backups", size: "13.2 GB"}]}
```
Response: "Total: 45.2 GB. Uploads: 32 GB (71%), Backups: 13.2 GB (29%)."

## Example 3: "Find all invoices from January"
```
search_objects(bucket: "invoices", prefix: "2025/01/") → [{key: "2025/01/INV-001.pdf", size: "48KB"}, ...]
```
Response: "Found 12 invoices in January 2025 (total: 580KB)."
