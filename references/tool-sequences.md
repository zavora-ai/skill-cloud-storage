# Cloud Storage Tool Sequences (12 tools)

| Tool | Purpose | Risk |
|------|---------|------|
| `list_buckets` | All buckets | read |
| `list_objects` | Objects in bucket (prefix filter) | read |
| `get_object_info` | Size, modified, content type | read |
| `download_object` | Get file content | read |
| `generate_presigned_url` | Time-limited share link | read |
| `upload_object` | Store file | write |
| `copy_object` | Duplicate to new location | write |
| `move_object` | Rename/relocate | write |
| `delete_object` | Remove (irreversible) | destructive |
| `create_bucket` | New bucket | write |
| `search_objects` | Find by prefix/pattern | read |
| `get_storage_usage` | Space used per bucket | read |

## Sequence: Upload and Share (2 calls)
```
1. upload_object(bucket: "docs", key: "reports/q1.pdf", content: bytes, content_type: "application/pdf")
2. generate_presigned_url(bucket: "docs", key: "reports/q1.pdf", expires_in: 3600)
   → "https://s3.../docs/reports/q1.pdf?X-Amz-Expires=3600&..."
```
