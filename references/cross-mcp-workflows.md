# Cloud Storage Cross-MCP Workflows

## Storage + PDF: Generate → Store → Share
```
PDF: create_invoice(data) → invoice.pdf
STORAGE: upload_object(bucket: "invoices", key: "2025/INV-001.pdf")
STORAGE: generate_presigned_url(key: "2025/INV-001.pdf", expires: 86400)
EMAIL: send_email(to: customer, body: "Download: [url]")
```

## Storage + Artifact: Build Archive
```
CICD: list_artifacts(run_id) → build output
STORAGE: upload_object(bucket: "builds", key: "v2.3.1/app.tar.gz")
ARTIFACT: write_artifact(provenance: {pipeline: run_id, hash: sha256})
```
