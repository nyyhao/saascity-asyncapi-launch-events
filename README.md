# SaaSCity AsyncAPI Launch Events

An [AsyncAPI 3.0.0](https://www.asyncapi.com) event specification and zero-dependency Python 3 validator CLI for SaaS launch, directory submission verification, and SEO readiness webhook pipelines.

Maintained by [SaaSCity](https://saascity.io).

## Channels & Events

| Channel | Event Type | Description |
| :--- | :--- | :--- |
| `launchPublished` | `launch.published` | Emitted when a SaaS launch becomes publicly indexed. |
| `directorySubmissionVerified` | `directory.submission.verified` | Emitted when a directory submission passes URL & metadata checks. |
| `seoAuditCompleted` | `seo.audit.completed` | Emitted when a launch-readiness SEO audit finishes with a 0–100 score. |

## Quick Start

Validate the AsyncAPI 3.0 specification and sample webhook payloads:

```bash
python3 scripts/validate_asyncapi.py --spec asyncapi.yaml examples/*.json
python3 -m unittest discover -s tests -v
```

## Related Resources

- [SaaSCity Launch Directory](https://saascity.io)
- [SaaSCity MCP Server Docs](https://saascity.io/mcp)
- [Free `robots.txt` Generator](https://saascity.io/free-tools/robots-txt-generator)
- [Free Domain Rating Checker](https://saascity.io/free-tools/domain-rating-checker)

## License

MIT © [SaaSCity](https://saascity.io)
