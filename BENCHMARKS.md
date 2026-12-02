# Live 25-Company AI Visibility, SEO & Security Posture Benchmark

- **Generated UTC**: `2026-12-02T13:38:33Z`
- **Engine**: [FastMesh Super-40 Meta-Router](https://super.fastmesh.dev/) (`S18 AI-Visibility` + `S23 Business-Teardown` + `S36 Security-Posture` + `S27 Cold-Proof-Email`)
- **Live Interactive Leaderboard**: https://super.fastmesh.dev/benchmarks
- **Live JSON Feed**: https://super.fastmesh.dev/benchmarks.json

| Rank | Domain | Digital Score | SEO | AI Visibility | `llms.txt` | `.well-known/mcp.json` | Security | Stack Tools | Top Actionable Gap |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `resend.com` | **98.7** | 100 | 100 | Yes | Yes | A (100) | 7 | Opportunity to add cross-tenant verified MCP endpoints for AI agent  |
| 2 | `firecrawl.dev` | **98.7** | 100 | 100 | Yes | Yes | A (100) | 5 | Opportunity to add cross-tenant verified MCP endpoints for AI agent  |
| 3 | `openrouter.ai` | **90.3** | 100 | 75 | Yes | No | A (100) | 9 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 4 | `apify.com` | **88.0** | 100 | 100 | Yes | Yes | A (88) | 12 | Missing HTTP security header: referrer-policy |
| 5 | `supabase.com` | **85.0** | 100 | 75 | Yes | No | A (95) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 6 | `exa.ai` | **85.0** | 100 | 75 | Yes | No | A (95) | 4 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 7 | `e2b.dev` | **85.0** | 100 | 75 | Yes | No | A (95) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 8 | `modal.com` | **85.0** | 100 | 75 | Yes | No | A (95) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 9 | `vercel.com` | **85.0** | 100 | 75 | Yes | No | A (95) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 10 | `raycast.com` | **85.0** | 100 | 75 | Yes | No | A (95) | 2 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 11 | `cursor.com` | **82.7** | 100 | 100 | Yes | Yes | B (81) | 7 | Missing HTTP security header: x-frame-options |
| 12 | `treg.to` | **79.7** | 100 | 75 | Yes | No | B (73) | 4 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 13 | `fastmesh.dev` | **78.0** | 95 | 75 | Yes | Yes | B (73) | 0 | Add Organization + SoftwareApplication JSON-LD schema |
| 14 | `dub.co` | **74.3** | 100 | 75 | Yes | No | B (81) | 2 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 15 | `linear.app` | **73.0** | 95 | 60 | Yes | No | A (88) | 7 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 16 | `tavily.com` | **72.0** | 100 | 100 | Yes | Yes | B (67) | 5 | Missing HTTP security header: content-security-policy |
| 17 | `browserbase.com` | **72.0** | 100 | 100 | Yes | Yes | B (67) | 4 | Missing HTTP security header: content-security-policy |
| 18 | `upstash.com` | **69.0** | 100 | 75 | Yes | No | B (74) | 7 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 19 | `mintlify.com` | **69.0** | 100 | 75 | Yes | No | B (74) | 2 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 20 | `cal.com` | **63.7** | 100 | 75 | Yes | No | B (67) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 21 | `composio.dev` | **58.7** | 85 | 75 | Yes | No | B (67) | 6 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 22 | `groq.com` | **49.0** | 95 | 20 | No | No | B (74) | 6 | Publish /llms.txt machine-readable product index |
| 23 | `posthog.com` | **48.7** | 80 | 50 | Yes | No | B (67) | 7 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 24 | `perplexity.ai` | **28.3** | 65 | 20 | No | No | C (60) | 0 | Publish /llms.txt machine-readable product index |
| 25 | `neon.tech` | **20.0** | 40 | 20 | No | No | C (60) | 0 | Publish /llms.txt machine-readable product index |

## Reproduce Live in 1 Command
```bash
curl -X POST https://teardown.fastmesh.dev/run \
  -H 'Content-Type: application/json' \
  -d '{"domain": "fastmesh.dev"}'
```
