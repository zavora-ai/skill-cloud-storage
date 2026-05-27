# Cloud Storage Skill

> Universal cloud storage for AI agents — upload, download, share, search, and manage files across AWS S3, Google Cloud Storage, Cloudflare R2, and MinIO.

[![Skill Standard](https://img.shields.io/badge/standard-agentskills.io-blue)](https://agentskills.io)
[![MCP Server](https://img.shields.io/badge/mcp--server-mcp--storage-green)](https://github.com/zavora-ai/mcp-storage)
[![ADK-Rust Enterprise](https://img.shields.io/badge/ADK--Rust-Enterprise-purple.svg)](https://enterprise.adk-rust.com)
[![License](https://img.shields.io/badge/license-Apache--2.0-orange)](LICENSE)

## What This Skill Does

| Workflow | Calls | What It Achieves |
|----------|-------|------------------|
| Upload | 1 | Store file with content type |
| Share | 1 | Time-limited presigned URL |
| Search | 1-2 | Find files by prefix/pattern |
| Organize | 1-2 | Copy, move, rename |
| Monitor | 1 | Storage usage per bucket |

### Providers Supported

| Provider | Setup |
|----------|-------|
| AWS S3 | Default credentials or env vars |
| Google Cloud Storage | HMAC keys (S3 interop) |
| Cloudflare R2 | Account ID + API token |
| MinIO | Endpoint + credentials |
| Any S3-compatible | Endpoint + credentials |

## Installation

```bash
git clone https://github.com/zavora-ai/skill-cloud-storage.git \
  ~/.skills/skills/cloud-storage
```

## Requirements

**Required:** `mcp-storage` (12 tools)
**Cross-MCP:** `mcp-pdf` (store generated docs), `mcp-email` (share via presigned URLs)

## Success Criteria

| Metric | Target |
|--------|--------|
| Safety | Never delete without confirmation |
| Sharing | Presigned URLs only (never public) |
| Organization | Content type set on every upload |

## Contributors

| [<img src="https://github.com/jkmaina.png" width="80px;" alt=""/><br /><sub><b>James Karanja Maina</b></sub>](https://github.com/jkmaina) |
|:---:|

## License

Apache-2.0 — Part of [ADK-Rust Enterprise](https://enterprise.adk-rust.com). Built with ❤️ by [Zavora AI](https://zavora.ai)
