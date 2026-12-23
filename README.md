# AI & SaaS Pricing Database (2026)

Open-source, machine-readable pricing dataset (**90 AI & SaaS tools**) and pure-Python cost calculators for developers, FinOps teams, and technical buyers.

Maintained by [ToolDEX](https://tool-dex.com/) — independent bilingual (EN/JA) AI & SaaS pricing reviews and breakeven analyses.

## What's Included

- **`data/tools.json`** & **`data/tools.csv`**: Structured 2026 pricing metadata for 90 tools (`official_url`, `pricing_model`, `has_free_tier`, `starting_paid_usd_month`, `self_hostable`, `license_type`, bilingual summaries, and verification dates).
- **`schema/tools.schema.json`**: JSON Schema (Draft 2020-12) for strict validation.
- **`calculators/pricing.py`**: Zero-dependency Python cost calculators with boundary-value unit tests (`make`, `supabase`, `vercel`, `cloudflare-pages`, `railway`, `langfuse`).
- **`scripts/validate.py`**: Automated CI validation script.

## Quick Start

### Load Dataset (Python)

```python
import json

with open("data/tools.json", encoding="utf-8") as f:
    tools = json.load(f)

self_hosted = [t["name"] for t in tools if t["self_hostable"]]
print(f"Total: {len(tools)} tools | Self-hostable: {len(self_hosted)}")
```

### Run Cost Calculators (Python)

```python
from calculators import calc_supabase, calc_vercel, calc_langfuse

print(calc_supabase(mau=120000, db_gb=12.0, projects=2))
print(calc_vercel(seats=5, egress_gb=1500.0, commercial=True))
print(calc_langfuse(monthly_units=2000000, seats=5))
```

### Validate & Test Locally

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

## 90-Tool Pricing Summary by Category

### Dev Tools & Cloud Infrastructure (34)

| Tool | Free Tier | Starting Paid (USD/mo) | Self-Host | Summary | Review |
|---|:---:|---:|:---:|---|---|
| [Bolt.new](https://bolt.new/) | Yes | $18 | No | Free / $18~ | [EN](https://tool-dex.com/bolt-new/) / [JA](https://tool-dex.com/ja/bolt-new-ja/) |
| [Claude Code](https://claude.com/product/claude-code) | No | $20 | No | Pro $20 / Max $100 / Ultra $200 / API | [EN](https://tool-dex.com/claude-code/) / [JA](https://tool-dex.com/ja/claude-code-ja/) |
| [Clerk](https://clerk.com/) | Yes | $20 | No | Free (50K MRU) / Pro $20/mo | [EN](https://tool-dex.com/clerk/) / [JA](https://tool-dex.com/ja/clerk-ja/) |
| [Cline](https://cline.bot/) | Yes | $9.99 | Apache-2.0 | $0 OSS / BYOK / ClinePass $9.99 | [EN](https://tool-dex.com/cline/) / [JA](https://tool-dex.com/ja/cline-ja/) |
| [Cloudflare Pages](https://pages.cloudflare.com/) | Yes | $5 | No | Free Unlimited / Workers $5 | [EN](https://tool-dex.com/cloudflare-pages/) / [JA](https://tool-dex.com/ja/cloudflare-pages-ja/) |
| [Coolify](https://coolify.io/) | Yes | $5 | MIT | Free OSS ($0) / Cloud $5/mo | [EN](https://tool-dex.com/coolify/) / [JA](https://tool-dex.com/ja/coolify-ja/) |
| [Cursor](https://www.cursor.com/) | Yes | $20 | No | Free Plan Available ($20/mo+) | [EN](https://tool-dex.com/cursor/) / [JA](https://tool-dex.com/ja/cursor-ja/) |
| [Fly.io](https://fly.io/) | Yes | $2.19 | No | $5 Free / PAYG (~$2.19+/mo) | [EN](https://tool-dex.com/fly-io/) / [JA](https://tool-dex.com/ja/fly-io-ja/) |
| [GitBook](https://www.gitbook.com/) | Yes | $12 | No | Free / $65+$12/user / $249+$12/user | [EN](https://tool-dex.com/gitbook/) / [JA](https://tool-dex.com/ja/gitbook-ja/) |
| [GitHub Copilot](https://github.com/features/copilot) | Yes | $10 | No | Free / Pro $10 ($15 Credits) | [EN](https://tool-dex.com/github-copilot/) / [JA](https://tool-dex.com/ja/github-copilot-ja/) |
| [Helicone](https://www.helicone.ai/) | Yes | $79 | Apache-2.0 | $0 Free (10K) / Pro $79/mo | [EN](https://tool-dex.com/helicone/) / [JA](https://tool-dex.com/ja/helicone-ja/) |
| [Inngest](https://www.inngest.com/) | Yes | $99 | Apache-2.0 | $0 Free (50K) / $99 Pro / $499 Business | [EN](https://tool-dex.com/inngest/) / [JA](https://tool-dex.com/ja/inngest-ja/) |
| [Langfuse](https://langfuse.com/) | Yes | $29 | MIT | $0 Free (50K) / Core $29/mo | [EN](https://tool-dex.com/langfuse/) / [JA](https://tool-dex.com/ja/langfuse-ja/) |
| [LangSmith](https://www.langchain.com/langsmith) | Yes | $39 | Apache-2.0 | $0 Free (5K) / Plus $39/seat | [EN](https://tool-dex.com/langsmith/) / [JA](https://tool-dex.com/ja/langsmith-ja/) |
| [Linear](https://linear.app/) | Yes | $10 | No | Free / From $10/user/mo | [EN](https://tool-dex.com/linear/) / [JA](https://tool-dex.com/ja/linear-ja/) |
| [Lovable](https://lovable.dev/) | Yes | $21 | No | Free / $21~ | [EN](https://tool-dex.com/lovable/) / [JA](https://tool-dex.com/ja/lovable-ja/) |
| [Mintlify](https://www.mintlify.com/) | Yes | $450 | No | Free Hobby / Pro $450/mo (Annual) | [EN](https://tool-dex.com/mintlify/) / [JA](https://tool-dex.com/ja/mintlify-ja/) |
| [Neon](https://neon.com/) | Yes | Custom / Metered | No | Free (100 CU-hrs) / $0 Base PAYG | [EN](https://tool-dex.com/neon/) / [JA](https://tool-dex.com/ja/neon-ja/) |
| [OpenCode](https://opencode.ai/) | Yes | $10 | MIT | $0 MIT / Go $10 / Plus $40 / Console | [EN](https://tool-dex.com/opencode/) / [JA](https://tool-dex.com/ja/opencode-ja/) |
| [PostHog](https://posthog.com/) | Yes | Custom / Metered | Open-Source | Free (1M Events) / Usage-Based | [EN](https://tool-dex.com/posthog/) / [JA](https://tool-dex.com/ja/posthog-ja/) |
| [Railway](https://railway.com/) | Yes | $5 | No | Free ($1) / Hobby $5 / Pro $20 | [EN](https://tool-dex.com/railway/) / [JA](https://tool-dex.com/ja/railway-ja/) |
| [Render](https://render.com/) | Yes | $7 | No | Free / Starter $7 / Pro $25 | [EN](https://tool-dex.com/render/) / [JA](https://tool-dex.com/ja/render-ja/) |
| [Replit](https://replit.com/) | Yes | $18 | No | Free / From $18/mo | [EN](https://tool-dex.com/replit/) / [JA](https://tool-dex.com/ja/replit-ja/) |
| [Resend](https://resend.com/) | Yes | $20 | No | Free (3K/mo) / Pro $20 (50K) | [EN](https://tool-dex.com/resend/) / [JA](https://tool-dex.com/ja/resend-ja/) |
| [Retool](https://retool.com/) | Yes | $10 | No | Free (5 Users) / Team $10 | [EN](https://tool-dex.com/retool/) / [JA](https://tool-dex.com/ja/retool-ja/) |
| [Sentry](https://sentry.io/) | Yes | $26 | Open-Source | Free (Dev) / Team ~$26/mo | [EN](https://tool-dex.com/sentry/) / [JA](https://tool-dex.com/ja/sentry-ja/) |
| [Supabase](https://supabase.com/) | Yes | $25 | Open-Source | Free / From $25/mo (Pro) | [EN](https://tool-dex.com/supabase/) / [JA](https://tool-dex.com/ja/supabase-ja/) |
| [TestSprite](https://estsprite.com/) | Yes | $19 | No | Free Tier (From $19/mo) | [EN](https://tool-dex.com/testsprite/) / [JA](https://tool-dex.com/ja/testsprite-ja/) |
| [Trigger.dev](https://trigger.dev/) | Yes | $10 | Apache-2.0 | $0 Free ($5 credit) / $10 Hobby / $50 Pro | [EN](https://tool-dex.com/trigger-dev/) / [JA](https://tool-dex.com/ja/trigger-dev-ja/) |
| [Turso](https://turso.tech/) | Yes | $4.99 | Open-Source | Free (100 DBs) / $4.99 / $24.92 | [EN](https://tool-dex.com/turso/) / [JA](https://tool-dex.com/ja/turso-ja/) |
| [Upstash](https://upstash.com/) | Yes | $10 | No | Free (500K cmds) / PAYG / Fixed $10+ | [EN](https://tool-dex.com/upstash/) / [JA](https://tool-dex.com/ja/upstash-ja/) |
| [v0 by Vercel](https://v0.app/) | Yes | $20 | No | Free / From $20/mo | [EN](https://tool-dex.com/v0/) / [JA](https://tool-dex.com/ja/v0-ja/) |
| [Vercel](https://vercel.com/) | Yes | $20 | No | Hobby Free / Pro $20/seat | [EN](https://tool-dex.com/vercel/) / [JA](https://tool-dex.com/ja/vercel-ja/) |
| [Windsurf](https://windsurf.com/) | Yes | $20 | No | Free / From $20/mo | [EN](https://tool-dex.com/windsurf/) / [JA](https://tool-dex.com/ja/windsurf-ja/) |

### AI Assistants & Automation (8)

| Tool | Free Tier | Starting Paid (USD/mo) | Self-Host | Summary | Review |
|---|:---:|---:|:---:|---|---|
| [ChatGPT](https://chatgpt.com/) | Yes | $20 | No | Free Plan Available ($20/mo+) | [EN](https://tool-dex.com/chatgpt/) / [JA](https://tool-dex.com/ja/chatgpt-ja/) |
| [Claude](https://claude.ai/) | Yes | $20 | No | Free Plan Available ($20/mo+) | [EN](https://tool-dex.com/claude/) / [JA](https://tool-dex.com/ja/claude-ja/) |
| [ElevenLabs](https://elevenlabs.io/) | Yes | $6 | No | Free / $6~ | [EN](https://tool-dex.com/elevenlabs/) / [JA](https://tool-dex.com/ja/elevenlabs-ja/) |
| [Gemini](https://gemini.google.com/) | Yes | $19.99 | No | Free Plan Available ($19.99/mo+) | [EN](https://tool-dex.com/gemini/) / [JA](https://tool-dex.com/ja/gemini-ja/) |
| [Lindy AI](https://www.lindy.ai/) | Yes | $49.99 | No | 7-Day Trial / From $49.99/mo | [EN](https://tool-dex.com/lindy/) / [JA](https://tool-dex.com/ja/lindy-ja/) |
| [Make](https://www.make.com/en/register) | Yes | $9 | No | Free / $9~ | [EN](https://tool-dex.com/make/) / [JA](https://tool-dex.com/ja/make-ja/) |
| [n8n](https://n8n.io/) | Yes | Custom / Metered | Open-Source | Free (Self-Host) / €20~ | [EN](https://tool-dex.com/n8n/) / [JA](https://tool-dex.com/ja/n8n-ja/) |
| [Zapier](https://zapier.com/) | Yes | $19.99 | No | Free / $19.99~ | [EN](https://tool-dex.com/zapier/) / [JA](https://tool-dex.com/ja/zapier-ja/) |

### Productivity & Collaboration (18)

| Tool | Free Tier | Starting Paid (USD/mo) | Self-Host | Summary | Review |
|---|:---:|---:|:---:|---|---|
| [Airtable](https://www.airtable.com/) | Yes | $20 | No | Free / From $20/mo | [EN](https://tool-dex.com/airtable/) / [JA](https://tool-dex.com/ja/airtable-ja/) |
| [Asana](https://asana.com/) | Yes | $10.99 | No | Free (2 Users) / From $10.99 | [EN](https://tool-dex.com/asana/) / [JA](https://tool-dex.com/ja/asana-ja/) |
| [Baserow](https://baserow.io/) | Yes | $10 | MIT | Free (OSS) / Cloud $10+ | [EN](https://tool-dex.com/baserow/) / [JA](https://tool-dex.com/ja/baserow-ja/) |
| [Bluedot](https://www.bluedothq.com/) | Yes | $14 | No | Free Tier (From $14/mo) | [EN](https://tool-dex.com/bluedot/) / [JA](https://tool-dex.com/ja/bluedot-ja/) |
| [Cal.com](https://cal.com/) | Yes | $12 | Open-Source | Free Unlimited / Teams $12 | [EN](https://tool-dex.com/cal-com/) / [JA](https://tool-dex.com/ja/cal-com-ja/) |
| [Calendly](https://calendly.com/) | Yes | $10 | No | Free (1 Type) / From $10/seat | [EN](https://tool-dex.com/calendly/) / [JA](https://tool-dex.com/ja/calendly-ja/) |
| [ClickUp](https://clickup.com/) | Yes | $9 | No | Free / From $9/mo | [EN](https://tool-dex.com/clickup/) / [JA](https://tool-dex.com/ja/clickup-ja/) |
| [Coda](https://coda.io/) | Yes | $12 | No | Free / $12 per Doc Maker | [EN](https://tool-dex.com/coda/) / [JA](https://tool-dex.com/ja/coda-ja/) |
| [Fireflies.ai](https://fireflies.ai/) | Yes | $10 | No | Free / From $10/mo | [EN](https://tool-dex.com/fireflies/) / [JA](https://tool-dex.com/ja/fireflies-ja/) |
| [Loom](https://www.loom.com/) | Yes | $15 | No | Free / From $15/mo | [EN](https://tool-dex.com/loom/) / [JA](https://tool-dex.com/ja/loom-ja/) |
| [Miro](https://miro.com/) | Yes | $8 | No | Free / From $8/member/mo | [EN](https://tool-dex.com/miro/) / [JA](https://tool-dex.com/ja/miro-ja/) |
| [Monday.com](https://monday.com/) | Yes | $9 | No | Free / From $9/seat | [EN](https://tool-dex.com/monday/) / [JA](https://tool-dex.com/ja/monday-ja/) |
| [NocoDB](https://nocodb.com/) | Yes | $12 | Open-Source | Free (OSS) / Cloud $12+ | [EN](https://tool-dex.com/nocodb/) / [JA](https://tool-dex.com/ja/nocodb-ja/) |
| [Notion](https://www.notion.so/) | Yes | $10 | No | Free / $10~ | [EN](https://tool-dex.com/notion/) / [JA](https://tool-dex.com/ja/notion-ja/) |
| [Notion AI](https://www.notion.so/product/ai) | Yes | Custom / Metered | No | Free Trial Available (Paid Add-on/Plan) | [EN](https://tool-dex.com/notion-ai/) / [JA](https://tool-dex.com/ja/notion-ai-ja/) |
| [Perplexity](https://www.perplexity.ai/) | Yes | $20 | No | Free Plan Available ($20/mo+) | [EN](https://tool-dex.com/perplexity/) / [JA](https://tool-dex.com/ja/perplexity-ja/) |
| [Raycast](https://www.raycast.com/) | Yes | $8 | No | Free / Pro $8/mo (AI Credits) | [EN](https://tool-dex.com/raycast/) / [JA](https://tool-dex.com/ja/raycast-ja/) |
| [Slack (Slack AI)](https://slack.com/) | Yes | $7.25 | No | Free / From $7.25/user/mo | [EN](https://tool-dex.com/slack/) / [JA](https://tool-dex.com/ja/slack-ja/) |

### Marketing, SEO & Growth (16)

| Tool | Free Tier | Starting Paid (USD/mo) | Self-Host | Summary | Review |
|---|:---:|---:|:---:|---|---|
| [Ahrefs](https://ahrefs.com/) | Yes | $29 | No | Free / From $29/mo | [EN](https://tool-dex.com/ahrefs/) / [JA](https://tool-dex.com/ja/ahrefs-ja/) |
| [beehiiv](https://www.beehiiv.com/) | Yes | $49 | No | Free (2,500 Subs) / Lite $49 | [EN](https://tool-dex.com/beehiiv/) / [JA](https://tool-dex.com/ja/beehiiv-ja/) |
| [Dageno AI](https://dageno.ai/) | Yes | $49 | No | Free Lookups (From $49/mo) | [EN](https://tool-dex.com/dageno-ai/) / [JA](https://tool-dex.com/ja/dageno-ai-ja/) |
| [Dub](https://dub.co/) | Yes | $60 | Open-Source | Free (1K Clicks) / Pro $60 | [EN](https://tool-dex.com/dub/) / [JA](https://tool-dex.com/ja/dub-ja/) |
| [HubSpot](https://www.hubspot.com/) | Yes | $20 | No | Free / From $20/seat | [EN](https://tool-dex.com/hubspot/) / [JA](https://tool-dex.com/ja/hubspot-ja/) |
| [Intercom (Fin AI)](https://www.intercom.com/) | Yes | $29 | No | From $29/seat + $0.99/res | [EN](https://tool-dex.com/intercom/) / [JA](https://tool-dex.com/ja/intercom-ja/) |
| [Jasper](https://www.jasper.ai/) | Yes | $59 | No | $59/mo~ (7-Day Trial) | [EN](https://tool-dex.com/jasper/) / [JA](https://tool-dex.com/ja/jasper-ja/) |
| [Kit](https://kit.com/) | Yes | $33 | No | Free (10K Subs) / Creator $33 | [EN](https://tool-dex.com/kit/) / [JA](https://tool-dex.com/ja/kit-ja/) |
| [OpusClip](https://www.opus.pro/) | Yes | $14.5 | No | Free / From $14.50/mo | [EN](https://tool-dex.com/opusclip/) / [JA](https://tool-dex.com/ja/opusclip-ja/) |
| [Plausible](https://plausible.io/) | Yes | $9 | AGPL-3.0 | From $9/mo / $0 Self-Hosted | [EN](https://tool-dex.com/plausible/) / [JA](https://tool-dex.com/ja/plausible-ja/) |
| [Semrush](https://www.semrush.com/) | Yes | $117 | No | Free Trial / From $117/mo | [EN](https://tool-dex.com/semrush/) / [JA](https://tool-dex.com/ja/semrush-ja/) |
| [Surfer SEO](https://surferseo.com/) | Yes | $49 | No | $49/mo~ (7-Day Trial) | [EN](https://tool-dex.com/surfer-seo/) / [JA](https://tool-dex.com/ja/surfer-seo-ja/) |
| [Tally](https://tally.so/) | Yes | $24 | No | Free Unlimited / Pro $24/mo | [EN](https://tool-dex.com/tally/) / [JA](https://tool-dex.com/ja/tally-ja/) |
| [Typeform](https://www.typeform.com/) | Yes | $28 | No | Free (10/mo) / From $28/mo | [EN](https://tool-dex.com/typeform/) / [JA](https://tool-dex.com/ja/typeform-ja/) |
| [Ubersuggest](https://neilpatel.com/ubersuggest/) | Yes | $16 | No | From $16/mo / $290 Lifetime | [EN](https://tool-dex.com/ubersuggest/) / [JA](https://tool-dex.com/ja/ubersuggest-ja/) |
| [Umami](https://umami.is/) | Yes | $20 | MIT | Free (100K) / Pro $20 / $0 OSS | [EN](https://tool-dex.com/umami/) / [JA](https://tool-dex.com/ja/umami-ja/) |

### Design, Video & Media (14)

| Tool | Free Tier | Starting Paid (USD/mo) | Self-Host | Summary | Review |
|---|:---:|---:|:---:|---|---|
| [Canva](https://www.canva.com/) | Yes | $12 | No | Free / From $12/mo | [EN](https://tool-dex.com/canva/) / [JA](https://tool-dex.com/ja/canva-ja/) |
| [Descript](https://www.descript.com/) | Yes | $16 | No | Free / From $16/mo | [EN](https://tool-dex.com/descript/) / [JA](https://tool-dex.com/ja/descript-ja/) |
| [Figma](https://www.figma.com/) | Yes | $16 | No | Free / From $16/mo (Full seat) | [EN](https://tool-dex.com/figma/) / [JA](https://tool-dex.com/ja/figma-ja/) |
| [Framer](https://www.framer.com/) | Yes | $10 | No | Free / From $10/mo | [EN](https://tool-dex.com/framer/) / [JA](https://tool-dex.com/ja/framer-ja/) |
| [Gamma](https://gamma.app/) | Yes | $9 | No | Free / $9~ | [EN](https://tool-dex.com/gamma/) / [JA](https://tool-dex.com/ja/gamma-ja/) |
| [HeyGen](https://www.heygen.com/) | Yes | $24 | No | Free / $24~ | [EN](https://tool-dex.com/heygen/) / [JA](https://tool-dex.com/ja/heygen-ja/) |
| [Kling AI](https://klingai.com/) | Yes | $8.8 | No | Free / From ~$8.80/mo | [EN](https://tool-dex.com/kling-ai/) / [JA](https://tool-dex.com/ja/kling-ai-ja/) |
| [Midjourney](https://www.midjourney.com/) | Yes | $10 | No | Paid Plans Only ($10/mo+) | [EN](https://tool-dex.com/midjourney/) / [JA](https://tool-dex.com/ja/midjourney-ja/) |
| [Runway](https://runwayml.com/) | Yes | $12 | No | Free / From $12/mo | [EN](https://tool-dex.com/runway/) / [JA](https://tool-dex.com/ja/runway-ja/) |
| [Softr](https://www.softr.io/) | Yes | $19 | No | Free (5 Users) / Basic $19 | [EN](https://tool-dex.com/softr/) / [JA](https://tool-dex.com/ja/softr-ja/) |
| [Suno](https://suno.com/) | Yes | $8 | No | Free / From $8/mo | [EN](https://tool-dex.com/suno/) / [JA](https://tool-dex.com/ja/suno-ja/) |
| [Synthesia](https://www.synthesia.io/) | Yes | $18 | No | Free / $18~ | [EN](https://tool-dex.com/synthesia/) / [JA](https://tool-dex.com/ja/synthesia-ja/) |
| [VEED.IO](https://www.veed.io/) | Yes | $12 | No | Free / From $12/mo | [EN](https://tool-dex.com/veed/) / [JA](https://tool-dex.com/ja/veed-ja/) |
| [Webflow](https://webflow.com/) | Yes | $15 | No | Free / From $15/mo | [EN](https://tool-dex.com/webflow/) / [JA](https://tool-dex.com/ja/webflow-ja/) |
---

## 日本語概要（Japanese Overview）

本リポジトリは、[ToolDEX（日本語版）](https://tool-dex.com/ja/) が一次情報を検証した **主要AI・海外SaaS 90ツールの料金データベース（JSON / CSV）** および **Python製コスト試算モジュール** を MIT ライセンスで公開するオープンソースプロジェクトです。

- **用途**: 社内ツール選定のコスト比較、チーム人数・従量課金の損益分岐点シミュレーション、LLM/RAG・BIツールへの構造化データ取り込み。
- **データ形式**: `data/tools.json`（厳格スキーマ検証済）および `data/tools.csv`（Excel / スプレッドシート直接読込対応）。
- **詳細レビュー・損益分岐分析**: 各ツールの日本語詳細レビューは表内 `[JA]` リンクから参照できます。

## Contributing & License

Pricing changes frequently. Pull requests with official pricing page citations are welcome—GitHub Actions automatically runs `scripts/validate.py` and unit tests on every PR.

Licensed under the [MIT License](LICENSE).
