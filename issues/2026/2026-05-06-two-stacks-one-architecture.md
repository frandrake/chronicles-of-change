---
title: Two Stacks, One Architecture
description: A sovereignty-tiered routing model for marketing organisations operating in a bifurcated AI market.
date: '2026-05-06'
date_source: substack
author: Francesco Federico
publication: Chronicles of Change
slug: two-stacks-one-architecture
url: https://www.francescofederico.com/newsletter/two-stacks-one-architecture
substack_url: https://chroniclesofchange.substack.com/p/two-stacks-one-architecture
word_count: 949
licence: CC-BY-4.0
---

# Two Stacks, One Architecture

*A sovereignty-tiered routing model for marketing organisations operating in a bifurcated AI market.*

By Francesco Federico · Chronicles of Change · 2026-05-06 · [Read on francescofederico.com](https://www.francescofederico.com/newsletter/two-stacks-one-architecture)

![Image](https://substackcdn.com/image/fetch/$s_!-4YT!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F8e9b45d5-8daf-4f29-97d8-db03427bbba2_1920x1080.png)

The US-China AI competition is usually framed as a strategic choice for Western enterprises — which side of the divergence to back. From the practitioner seat, that framing has been overtaken by events. Cursor uses Alibaba’s Qwen as the open-source base for its internal model. Airbnb [relies heavily on Qwen for user-facing features](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/). Andreessen Horowitz partner Martin Casado estimates that [roughly 80% of startups building on open-source AI stacks are running Chinese models](https://www.shashi.co/2026/04/american-enterprises-are-quietly.html). Western frontier labs still hold a clear lead on benchmark capability and on the licensing position that matters for regulated workloads. The question for marketing leaders is how to architect a procurement and governance model that uses both without accumulating risk.

## Focus On: The structural divergence

The US and Chinese AI ecosystems are no longer running the same playbook. American hyperscalers will spend a combined $650 billion on AI capex this year, with Microsoft alone having spent $80 billion in 2025. [Alibaba’s announced AI investment is $53 billion over three years](https://www.brookings.edu/articles/competing-ai-strategies-for-the-us-and-china/). The compute gap is wide and widening, but it cuts both ways. Chinese labs, constrained on advanced silicon, organised around open weights and inference efficiency. The result is a different theory of value creation — closed frontier capability on the American side, open-weight diffusion across the economy on the Chinese side.

The token-share data tells the story. Chinese AI providers crossed [45% of OpenRouter traffic by April 2026](https://www.digitalapplied.com/blog/chinese-ai-models-q2-2026-market-share-report), up from less than 2% a year earlier. A documented enterprise benchmark — 50,000 financial documents per day — costs $4,200 per month on a Western frontier model and [$210 on DeepSeek V4](https://particula.tech/blog/deepseek-v4-qwen-open-source-ai-disruption), with accuracy within two percentage points. That gap is not a temporary subsidy. ByteDance owns Douyin and CapCut. Kuaishou operates China’s second-largest short-video platform. The training corpora available to Chinese labs are the corpora they themselves run. DeepSeek V4 trains and runs on Huawei Ascend silicon, no Nvidia. Domestic Chinese chips reached 41% of the country’s AI chip market in 2025.

### The convergence is happening at both ends

Here is the part many miss. While Western boardrooms argue over decoupling, the open-versus-closed axis those arguments rest on is collapsing. [Alibaba broke with its open-source approach in late April 2026](https://www.japantimes.co.jp/commentary/2026/05/01/world/china-cant-quit-open-ai/), releasing its third proprietary AI model. Meta is reportedly considering keeping its forthcoming flagship — codenamed Avocado — closed, departing from the Llama tradition. The momentum at the open-weight end runs the other way: [Chinese models accounted for 41% of Hugging Face downloads](https://thenewstack.io/china-leads-open-ai-models/) between February 2025 and February 2026, compared with 36.5% for US models, with Baidu, ByteDance, and Tencent all expanding their open-source release cadence by an order of magnitude. Both moves are commercial responses to the same observation: open weights drive adoption and proprietary weights capture revenue, and at frontier scale you cannot have both with the same model. Any marketing organisation standardising on a single stack — Western or Chinese, open or closed — is locking in a position the underlying market is actively unwinding.

### The architecture: sovereignty-tiered routing

The CMO question is architectural. The model that holds up under stress, from conversations with peers running enterprise AI procurement, is a three-tier routing structure organised around data sensitivity rather than vendor origin.

The volume tier handles high-throughput workloads — classification, extraction, summarisation, translation, content variants, A/B test assets. These run on the cheapest production-quality model that meets the workload’s accuracy bar, frequently a self-hosted open-weight model regardless of origin, with the data never leaving the organisation’s cloud region. Documented savings versus a single-frontier-model default range from 60 to 90% depending on workload mix.

The frontier tier handles workloads where reasoning quality, agentic capability, or licensing position justifies the premium. These run on Western frontier models with commercial guardrails and enterprise contracts — Anthropic, OpenAI, Google. Smaller share of token volume, larger share of governance attention. Both are correct.

The sovereignty tier sits across the other two. It governs which model classes are permitted for which data classes — customer PII, financial data, regulated content, brand-sensitive creative — with the policy written down where finance, legal, and procurement can sign it. As I argued in earlier issues on agentic AI layers, routing tasks across heterogeneous models is itself an agentic problem. The marketing organisations that built that orchestration layer for text workloads have a structural head start when it extends to image, audio, and video.

### What this means for the next twelve months

Three concrete consequences. Procurement language should describe model classes — frontier-licensed, open-weight self-hosted, hosted-API third-party — rather than vendor names. Vendor relationships will shift faster than procurement cycles can absorb if the contracts are written around individual companies. The policy that governs which tier handles which workload needs to live in writing, not in the engineering team’s heads, because engineering teams are already making model selection decisions and the policy gap is what creates compliance debt. The architecture investment compounds: the marketing organisations that build the routing layer this quarter will run more creative tests, in more markets, at lower cost than the ones that wait.

The sharpest version of this trade-off is already visible in advertising production, where the cost, quality, and IP triangle has broken in public over the past three months. More on that next week.

## Follow me
That’s all for this week. To keep up with the latest in generative AI and its relevance to your digital transformation programs, follow me on LinkedIn or subscribe to this newsletter.

*Disclaimer: The views and opinions expressed in Chronicles of Change and on my social media accounts are my own and do not necessarily reflect the official policy or position of S&P Global.*
