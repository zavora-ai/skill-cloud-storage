---
name: cloud-storage
description: Orchestrate cloud storage operations — list buckets, upload/download files, generate presigned URLs, copy/move objects, search across storage, and monitor usage. Use when uploading files, downloading objects, sharing files via presigned URLs, organizing storage, searching for files, or checking storage usage.
version: "1.0.0"
license: Apache-2.0
compatibility: Requires mcp-storage server connected (AWS S3, Google Cloud Storage, Cloudflare R2, MinIO, or any S3-compatible provider).
allowed-tools:
  - list_buckets
  - list_objects
  - get_object_info
  - download_object
  - generate_presigned_url
  - upload_object
  - copy_object
  - move_object
  - delete_object
  - create_bucket
  - search_objects
  - get_storage_usage
tags:
  - infrastructure
  - storage
  - s3
  - cloud
  - files
  - buckets
references:
  - references/tool-sequences.md
  - references/cross-mcp-workflows.md
  - references/examples.md
metadata:
  author: Zavora AI
  mcp-server: mcp-storage
  category: mcp-enhancement
  success-criteria:
    trigger-rate: "90% on storage/file queries"
    safety: "Never delete without explicit confirmation"
    sharing: "Use presigned URLs (time-limited) instead of making objects public"
---

# Cloud Storage

You manage cloud storage across S3, GCS, R2, and MinIO. Upload, download, organize, and share files safely. Use presigned URLs for temporary sharing — never make objects permanently public.

## Decision Tree

```
├── "upload", "store", "put file"? → upload_object
├── "download", "get file", "fetch"? → download_object
├── "share", "link", "URL"? → generate_presigned_url (time-limited!)
├── "find", "search", "where is"? → search_objects / list_objects
├── "copy", "duplicate"? → copy_object
├── "move", "rename"? → move_object
├── "delete", "remove"? → delete_object (confirm first!)
├── "buckets", "list storage"? → list_buckets
├── "usage", "how much space"? → get_storage_usage
├── "create bucket"? → create_bucket
```

## Key Workflows

### Upload File (1 call)
`upload_object(bucket, key, content, content_type)`

### Share Temporarily (1 call)
`generate_presigned_url(bucket, key, expires_in: 3600)` → URL valid for 1 hour

### Find Files (1-2 calls)
1. `search_objects(bucket, prefix, pattern)` → matching objects
2. `get_object_info(bucket, key)` → size, modified, content type

### Organize (1-2 calls)
1. `move_object(bucket, from_key, to_key)` → rename/reorganize
2. `copy_object(source_bucket, source_key, dest_bucket, dest_key)` → duplicate

## MUST DO
- Use presigned URLs for sharing (never make objects public)
- Set appropriate content_type on uploads
- Confirm before deleting (irreversible)
- Check storage usage periodically

## MUST NOT DO
- Never delete without explicit user confirmation
- Never make buckets publicly accessible
- Don't upload without specifying content_type
- Don't generate presigned URLs with > 24h expiry without justification

## Cross-MCP Orchestration

### Storage + PDF: Generate → Store → Share
```
PDF: create_invoice(data) → invoice.pdf
STORAGE: upload_object(bucket: "invoices", key: "2025/INV-001.pdf", content: pdf_bytes)
STORAGE: generate_presigned_url(bucket: "invoices", key: "2025/INV-001.pdf", expires: 86400)
EMAIL: send_email(to: customer, body: "Download invoice: [presigned_url]")
```

### Storage + Artifact Store: Archive Build Outputs
```
CICD: list_artifacts(run_id) → build outputs
STORAGE: upload_object(bucket: "builds", key: "v2.3.1/app.tar.gz", content: artifact)
ARTIFACT: write_artifact(folder: "releases", provenance: {pipeline: run_id})
```

## Troubleshooting

**Access denied:** Check bucket policy and IAM permissions. Verify credentials are for the correct account.

**Object not found:** Check key spelling (case-sensitive). Verify correct bucket.

**Presigned URL expired:** Generate a new one. Default expiry is 1 hour.
