# FastMesh Super-40 MCP & Routed API Gateway (`super.fastmesh.dev`)

**One MCP server & one routed REST API giving AI agents 40 high-leverage 2nd-order & 3rd-order tools — pay only on verified hits (`$0` on misses), backed by a cross-tenant verified archive cache (`90%` repeat discount) and zero-cost open-data + wholesale waterfall routing.**

- **Live Super-Catalog Hub**: https://super.fastmesh.dev
- **Live MCP Endpoint (JSON-RPC 2.0)**: `https://super.fastmesh.dev/mcp`
- **Discovery Manifest**: `https://super.fastmesh.dev/.well-known/mcp.json`
- **Full 115+ Endpoint Directory**: https://fastmesh.dev/directory.html

## Universal Prepaid Credit Packs (1 Balance Across All 40 Tools)
- **Starter Wallet (`$19`)**: https://www.creem.io/product/prod_5YTmBS1AJVStf0nTYjKaP2
- **Pro Wallet (`$79`, +15% Bonus)**: https://www.creem.io/product/prod_4TXd1wGn4p1yOlHy9YEfqe
- **Scale Wallet (`$249`, +30% Bonus)**: https://www.creem.io/product/prod_3eyoWKwE8jQm6LHceGFjKn

## 10-Second Quickstart

### Direct REST (`curl`)
```bash
curl -X POST https://super.fastmesh.dev/v2/fastmesh.action.business_teardown \
  -H "Content-Type: application/json" \
  -d '{"domain": "fastmesh.dev"}'
```

### MCP Client Config (JSON)
```json
{
  "mcpServers": {
    "fastmesh-super40": {
      "url": "https://super.fastmesh.dev/mcp"
    }
  }
}
```

### Zero-Dependency Stdio MCP Bridge (`fastmesh_super_mcp.py`)
```bash
python3 fastmesh_super_mcp.py --list
python3 fastmesh_super_mcp.py --call fastmesh.action.business_teardown '{"domain":"fastmesh.dev"}'
```

## 20 Routed Data Primitives (`S01-S20`)
| Code | Tool | Endpoint | Price / Hit | Summary |
| :--- | :--- | :--- | :---: | :--- |
| `S01` | [Find-People-Anything](https://findpeople.fastmesh.dev) | `POST /v2/fastmesh.people.search` | `$0.0150` | Multi-source developer, founder & executive finder (GitHub/HN/team-page Free-Tier + Archive-Cache cache + Wholesale waterfall) at 1/3 Treg cost. |
| `S02` | [Find-Business-Anything](https://findbusiness.fastmesh.dev) | `POST /v2/fastmesh.business.search` | `$0.0150` | Global B2B & local business finder combining OpenStreetMap, Schema.org, SEC/RDAP Free-Tier + Wholesale maps waterfall. |
| `S03` | [Find-Email-Anything](https://findemail.fastmesh.dev) | `POST /v2/fastmesh.people.email.find` | `$0.0200` | Corporate email discovery via live page scrape, GitHub commits, pattern permutation + MX/SPF validation + Wholesale fallback. |
| `S04` | [Verify-Email-Anything](https://verifyemail.fastmesh.dev) | `POST /v2/fastmesh.people.email.verify` | `$0.0080` | Deterministic RFC syntax, live MX/SPF/DMARC, disposable-domain, and role-account email deliverability scorer. |
| `S05` | [Find-Phone-Anything](https://findphone.fastmesh.dev) | `POST /v2/fastmesh.people.phone.find` | `$0.0350` | Public business & contact phone extractor with E.164 normalization, country detection, and budget-capped Wholesale lookup. |
| `S06` | [Enrich-Company-Anything](https://enrichco.fastmesh.dev) | `POST /v2/fastmesh.company.enrich` | `$0.0200` | Full firmographic dossier from homepage, JSON-LD, DNS/TLS, GitHub org, socials & pricing detection. |
| `S07` | [Web-Extract-Anything](https://webextract.fastmesh.dev) | `POST /v2/fastmesh.web.extract` | `$0.0100` | Anti-fake-200 URL to clean Markdown, JSON-LD, links, emails & metadata extractor with 0-COGS Free-Tier direct engine. |
| `S08` | [Web-Search-Anything](https://websearch.fastmesh.dev) | `POST /v2/fastmesh.web.search` | `$0.0100` | Real-time technical & commercial search aggregating HN Algolia, GitHub, Wikipedia & Wholesale search waterfall. |
| `S09` | [SERP-Maps-Anything](https://serpmaps.fastmesh.dev) | `POST /v2/fastmesh.serp.maps` | `$0.0150` | Geo-coordinate POI & local competitor map search powered by OSM Nominatim Free-Tier + Google Maps Wholesale fallback. |
| `S10` | [SERP-Organic-Anything](https://serporganic.fastmesh.dev) | `POST /v2/fastmesh.serp.organic` | `$0.0150` | Organic search ranking, entity visibility & competitor URL tracker with Free-Tier open index + Wholesale SERP fallback. |
| `S11` | [Ad-Spy-Anything](https://adspy.fastmesh.dev) | `POST /v2/fastmesh.ads.spy` | `$0.0250` | Competitor ad-pixel, retargeting stack (Meta/Google/TikTok/LinkedIn), UTM funnel & creative telemetry scanner. |
| `S12` | [Social-Radar-Anything](https://socialradar.fastmesh.dev) | `POST /v2/fastmesh.social.radar` | `$0.0150` | Cross-platform handle, GitHub, HN, Reddit & rel=me social presence resolver in one unified call. |
| `S13` | [TechStack-Xray-Anything](https://techstack.fastmesh.dev) | `POST /v2/fastmesh.techstack.xray` | `$0.0120` | Live HTTP header, script, CDN, payments, analytics, auth & observability detector across 35+ signatures. |
| `S14` | [Funding-Radar-Anything](https://fundingradar.fastmesh.dev) | `POST /v2/fastmesh.funding.radar` | `$0.0250` | SEC EDGAR Form D & public news/HN funding signal scanner with estimated stage and runway indicators. |
| `S15` | [Reviews-Mine-Anything](https://reviewsmine.fastmesh.dev) | `POST /v2/fastmesh.reviews.mine` | `$0.0200` | Product sentiment, pain-point & churn-trigger miner across HN discussions, JSON-LD ratings & Wholesale Trustpilot. |
| `S16` | [Jobs-Signal-Anything](https://jobssignal.fastmesh.dev) | `POST /v2/fastmesh.jobs.signal` | `$0.0200` | Live Greenhouse/Lever/Ashby public job-board & hiring-velocity budget signal detector. |
| `S17` | [SEO-Backlinks-Anything](https://seobacklinks.fastmesh.dev) | `POST /v2/fastmesh.seo.backlinks` | `$0.0200` | Live technical SEO, sitemap.xml, robots.txt, canonical, external link profile & authority readiness audit. |
| `S18` | [AI-Visibility-Anything](https://aivisibility.fastmesh.dev) | `POST /v2/fastmesh.ai.visibility` | `$0.0180` | GEO / LLM-citation readiness grader inspecting llms.txt, /.well-known/mcp.json, JSON-LD & entity clarity. |
| `S19` | [Creator-Hooks-Anything](https://creatorhooks.fastmesh.dev) | `POST /v2/fastmesh.creator.hooks` | `$0.0200` | Viral opening-hook, title-formula & high-engagement angle miner across live community discussions & Wholesale social. |
| `S20` | [Domain-Intel-Anything](https://domainintel.fastmesh.dev) | `POST /v2/fastmesh.domain.intel` | `$0.0150` | Deep live DNS (A/MX/TXT/SPF/DMARC), TLS certificate SANs, security headers & RDAP risk dossier. |

## 20 Composite Action Engines (`S21-S40`)
| Code | Tool | Endpoint | Price / Hit | Summary |
| :--- | :--- | :--- | :---: | :--- |
| `S21` | [Lead-Signals-Anything](https://leadsignals.fastmesh.dev) | `POST /v2/fastmesh.action.lead_signals` | `$0.0650` | Treg lead-signals killer: fuses techstack + jobs + funding + email signals into hot buying-intent accounts. |
| `S22` | [Make-UGC-Anything](https://makeugc.fastmesh.dev) | `POST /v2/fastmesh.action.make_ugc` | `$0.0750` | Treg make-ugc killer: extracts product value props + viral hooks into 5-10 ready-to-shoot UGC scripts & SRTs. |
| `S23` | [Business-Teardown-Anything](https://teardown.fastmesh.dev) | `POST /v2/fastmesh.action.business_teardown` | `$0.0850` | 10x Business API: single-domain boardroom teardown chaining enrich + techstack + SEO + GEO + ads + security. |
| `S24` | [Local-Lead-Pack-Anything](https://localleads.fastmesh.dev) | `POST /v2/fastmesh.action.local_lead_pack` | `$0.0600` | Finds local SMBs via OSM/Maps, audits web/SSL/SEO gaps, and ranks highest-urgency agency pitch targets. |
| `S25` | [SaaS-Bill-Assassin](https://billkiller.fastmesh.dev) | `POST /v2/fastmesh.action.saas_bill_assassin` | `$0.0650` | Scans any domain's live SaaS stack and outputs estimated monthly bloat + open-source/FastMesh savings plan. |
| `S26` | [Competitor-Battlecard-Anything](https://battlecard.fastmesh.dev) | `POST /v2/fastmesh.action.competitor_battlecard` | `$0.0750` | Live side-by-side comparison of 2+ domains across tech stack, GEO readiness, pricing cues & buyer weaknesses. |
| `S27` | [Cold-Proof-Email-Anything](https://coldproof.fastmesh.dev) | `POST /v2/fastmesh.action.cold_proof_email` | `$0.0550` | Finds real live technical/SEO/security flaws on a prospect's site and drafts evidence-backed outreach copy. |
| `S28` | [GEO-Domination-Anything](https://geoblitz.fastmesh.dev) | `POST /v2/fastmesh.action.geo_domination` | `$0.0700` | Audits AI citation gaps on any domain and emits ready-to-deploy llms.txt, JSON-LD & comparison-page HTML. |
| `S29` | [API-Swallow-Blueprint](https://swallowspec.fastmesh.dev) | `POST /v2/fastmesh.action.api_swallow_blueprint` | `$0.0600` | Inspects any SaaS docs URL (llms.txt/sitemap/openapi) and compiles OpenAPI 3.1 + MCP tool + Bazaar card spec. |
| `S30` | [Vendor-Risk-KYB-Anything](https://vendorrisk.fastmesh.dev) | `POST /v2/fastmesh.action.vendor_risk_kyb` | `$0.0800` | Cryptographically signed B2B counterparty trust & fraud scorecard combining DNS/TLS/SPF/DMARC/domain age. |
| `S31` | [Churn-Poacher-Anything](https://churnpoach.fastmesh.dev) | `POST /v2/fastmesh.action.churn_poacher` | `$0.0650` | Surfaces public competitor user frustration threads and synthesizes targeted migration & switch-offer hooks. |
| `S32` | [Pricing-Intel-Anything](https://pricingintel.fastmesh.dev) | `POST /v2/fastmesh.action.pricing_intel` | `$0.0550` | Extracts live pricing tiers, usage meters & overage anchors from any SaaS pricing URL + undercut band math. |
| `S33` | [Investor-DD-Anything](https://investordd.fastmesh.dev) | `POST /v2/fastmesh.action.investor_dd` | `$0.0950` | Rapid VC/angel diligence dossier fusing tech stack, GitHub velocity, hiring signals, SEO moat & red flags. |
| `S34` | [Bounty-Sniper-Anything](https://bountysniper.fastmesh.dev) | `POST /v2/fastmesh.action.bounty_sniper` | `$0.0500` | Scans live GitHub public bounty issues, computes EV = payout * win_prob / hours, and outputs patch plan. |
| `S35` | [Supply-Chain-Xray-Anything](https://supplyxray.fastmesh.dev) | `POST /v2/fastmesh.action.supply_chain_xray` | `$0.0850` | Evaluates BOM HS codes, origin-destination tariff corridors, single-source risk & dual-sourcing landed cost. |
| `S36` | [Security-Posture-Anything](https://secposture.fastmesh.dev) | `POST /v2/fastmesh.action.security_posture` | `$0.0600` | External attack-surface grader checking TLS version, HSTS/CSP/XFO/Permissions-Policy & SPF/DMARC configs. |
| `S37` | [MCP-Monetizer-Anything](https://mcpmonetize.fastmesh.dev) | `POST /v2/fastmesh.action.mcp_monetizer` | `$0.0650` | Turns any public API URL into MCP tool definitions, Creem prepaid tiers, Bazaar card JSON & unit-economics. |
| `S38` | [Talent-Xray-Anything](https://talentxray.fastmesh.dev) | `POST /v2/fastmesh.action.talent_xray` | `$0.0550` | Deterministic GitHub engineering velocity, language breadth, star leverage & shipping-consistency grader. |
| `S39` | [Acquisition-Scout-Anything](https://acquirescout.fastmesh.dev) | `POST /v2/fastmesh.action.acquisition_scout` | `$0.0900` | Evaluates micro-SaaS target domain's SEO/tech/monetization upside, valuation multiple band & LOI thesis. |
| `S40` | [Revenue-Autopilot-Anything](https://revpilot.fastmesh.dev) | `POST /v2/fastmesh.action.revenue_autopilot` | `$0.0750` | Empire meta-optimizer auditing live FastMesh routes, Creem SKUs & Bazaar cards to emit ranked MRR actions. |

## Routing Guarantees
1. **BYOK Pass-Through**: Pass `X-FastMesh-BYOK-Provider` for `$0` routing fee.
2. **Cross-Tenant Verified Archive Cache**: Repeat queries hit SHA-256 verified cache at `10%` of base price.
3. **Anti-Fake-200 Protection**: Empty payloads, HTML shells, or timeouts automatically bill `$0`.
4. **Hard Budget Guard**: Pass `X-FastMesh-Route-Max-Cost: <micros>` to abort before invocation if exceeded.

## Live 25-Company Benchmark (Sample Top 5)
Full live leaderboard: https://super.fastmesh.dev/benchmarks ([BENCHMARKS.md](./BENCHMARKS.md))

| Rank | Domain | Digital Score | SEO | AI Visibility | `llms.txt` | `.well-known/mcp.json` | Security | Stack Tools | Top Actionable Gap |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | `resend.com` | **98.7** | 100 | 100 | Yes | Yes | A (100) | 7 | Opportunity to add cross-tenant verified MCP endpoints for AI agent  |
| 2 | `firecrawl.dev` | **98.7** | 100 | 100 | Yes | Yes | A (100) | 5 | Opportunity to add cross-tenant verified MCP endpoints for AI agent  |
| 3 | `openrouter.ai` | **90.3** | 100 | 75 | Yes | No | A (100) | 9 | Expose /.well-known/mcp.json for zero-friction agent discovery |
| 4 | `apify.com` | **88.0** | 100 | 100 | Yes | Yes | A (88) | 12 | Missing HTTP security header: referrer-policy |
| 5 | `supabase.com` | **85.0** | 100 | 75 | Yes | No | A (95) | 3 | Expose /.well-known/mcp.json for zero-friction agent discovery |
