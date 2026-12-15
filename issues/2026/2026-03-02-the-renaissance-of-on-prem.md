---
title: The Renaissance of On-Prem
description: Why data control, token economics, and a landmark court ruling are reversing fifteen years of cloud migration
date: '2026-03-02'
date_source: substack
author: Francesco Federico
publication: Chronicles of Change
slug: the-renaissance-of-on-prem
url: https://www.francescofederico.com/newsletter/the-renaissance-of-on-prem
substack_url: https://chroniclesofchange.substack.com/p/the-renaissance-of-on-prem
word_count: 1996
licence: CC-BY-4.0
---

# The Renaissance of On-Prem

*Why data control, token economics, and a landmark court ruling are reversing fifteen years of cloud migration*

By Francesco Federico · Chronicles of Change · 2026-03-02 · [Read on francescofederico.com](https://www.francescofederico.com/newsletter/the-renaissance-of-on-prem)

![Image](https://substackcdn.com/image/fetch/$s_!3CEh!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Feb50df40-a337-478a-946a-c77f7439fabe_1920x1080.png)

Infrastructure is strategic again. For fifteen years, the cloud migration narrative ran in one direction: shed your servers, embrace elastic compute, convert capital expenditure to operational expenditure, and never look back. In this essay, we explore why I am convinced that AI is now fracturing this narrative.

## Focus On: Why AI Reverses the Cloud Calculus

The enterprise cloud thesis was built on a set of assumptions that held remarkably well from 2008 to 2023. Shared compute was cheaper than owned compute. Scale advantages accrued to hyperscalers. Data gravity pulled workloads toward whichever provider held the most of your estate. The economics were clear, and the migration was rational.

AI disrupts every one of those assumptions. Not because the technology is new — enterprises have run machine learning workloads in the cloud for decades — but because generative AI introduces two forces that the original cloud calculus never anticipated: uncontrolled data leakage at the prompt layer, and inference costs that scale with cognitive intensity rather than storage volume. Together, these forces are producing something I didn’t expect to write about in 2026: a rational, economics-driven case for bringing critical AI workloads back behind the corporate perimeter.

Consider what happens when an employee pastes a confidential pricing model into ChatGPT, or when an AI agent processes a strategy deck through a public API endpoint. The prompt, the context, the document — all of it flows to a third-party provider. Metadata is logged. Traces are retained. In some configurations, your proprietary knowledge becomes training signal for the next model iteration. Even those enterprises using their own orchestration layer eventually call a third party API and obfuscation techniques don’t always fit all use cases nor are bullet proof.

The result? The enterprise doesn’t just lose a file; it loses the informational asymmetry that makes the file valuable in the first place.

Legal exposure is already crystallising. On February 10, 2026, Judge Rakoff of the Southern District of New York [ruled in](https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/) *[United States v. Heppner](https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/)* that documents a defendant generated using a consumer AI tool were not protected by attorney-client privilege or work product doctrine — in part because the platform’s terms of service permitted data collection and third-party disclosure, destroying any expectation of confidentiality. The ruling applies traditional privilege principles to a new context, but its implications are far-reaching: any enterprise routing sensitive material through a AI endpoint faces an analogous exposure. For highly regulated industries — financial services, insurance, defence, pharmaceuticals — this is a risk to be eliminated.

### The Token Economics Problem

The second force is economic, and it is brutally concrete. Christopher Penn, one of the more rigorous practitioners in the AI space, recently laid out the arithmetic in his [Almost Timely newsletter](https://almosttimely.substack.com/): API costs for frontier models like Claude Opus run at [$15 per million input tokens and $75 per million output tokens](https://docs.anthropic.com/en/docs/about-claude/models). At agent-scale usage — where autonomous systems execute multi-step workflows continuously — a single agent can consume $300 per day. That’s approximately $100,000 per year. Per agent.

The question every CFO will eventually ask is straightforward: at what point does the token budget for an AI agent exceed the fully loaded cost of the employee it augments? For many enterprise use cases, that crossover is closer than most technology leaders want to admit. And unlike salaries, token costs don’t plateau. They scale with usage intensity — more complex reasoning, longer context windows, multi-step agent chains — all of it compounds. Enterprises now need token budgets, ROI thresholds per agent, and productivity multiples to justify the spend. This is a management discipline that didn’t exist eighteen months ago.

The hyperscaler pricing model exacerbates the problem. AWS Bedrock, Azure OpenAI, Google Cloud’s Vertex AI — all bundle infrastructure overhead into access costs. Spot pricing volatility on GPU-specialist providers like [CoreWeave](https://www.coreweave.com/) introduces further unpredictability. Long-term GPU commitments are required to secure capacity, yet the training-versus-inference infrastructure mismatch means enterprises often pay for capability profiles they don’t need. Cloud AI is viable for experimentation. It becomes structurally expensive at enterprise-wide deployment scale.

Penn’s analysis also illuminates the emerging counter-strategy. Open-weight models hosted through inference providers like [DeepInfra](https://deepinfra.com/) now offer comparable intelligence to previous-generation frontier models at a fraction of the cost — in some cases, one-twentieth. Models like GLM-5, Kimi K2.5, and Minimax-M2.5 deliver what was state of the art weeks ago at commodity pricing. Independent benchmarking from [Artificial Analysis](https://artificialanalysis.ai/models) confirms that the intelligence-to-cost ratio for open-weight models has reached a tipping point: the raw intelligence layer is commoditising faster than the pricing of closed-weight providers reflects.

This creates a strategic opening. If the model layer is commoditising, the durable competitive advantage shifts to whoever controls the data layer — and the infrastructure that governs access to it.

### The Architecture of Control

What does a post-cloud AI architecture actually look like? Not the nostalgic image of a 1990s server room, but something more purposeful and hybrid.

The first is the powerful desktop as local inference node. Apple’s Mac Studio with M-series silicon can now run meaningful open-weight models locally, with zero network dependency and complete data containment. For individual knowledge workers handling sensitive material — legal professionals, strategists, analysts — this is already viable.

The second pattern is the centralised internal AI cluster: a modern reincarnation of the VAX terminal model, where a private GPU fleet serves inference requests across the organisation. The data never leaves the corporate perimeter. The models are open-weight, enterprise-wrapped, and governed by internal policy rather than a third party’s terms of service.

The third is the hybrid architecture, which is likely where most large enterprises will land. Sensitive (or vertical) workloads — those involving core intellectual property, regulatory-constrained data, or competitive intelligence — run on private infrastructure. Commodity (or horizontal) workloads — summarisation, translation, routine content generation — remain in the cloud, where elastic scale still offers genuine value. The routing logic between these tiers becomes a governance function: classify the data, classify the task, route accordingly. It’s not unlike how enterprises already manage data residency across jurisdictions — but applied to the cognitive layer rather than the storage layer.

There is also a middle tier worth noting: hosted open-weight models with zero data retention policies. Inference providers like [DeepInfra](https://deepinfra.com/), [Together AI](https://www.together.ai/), and [Fireworks AI](https://fireworks.ai/) offer the cost advantages of open-weight models with contractual commitments to not retain prompt data. This isn’t the same as true on-prem containment — a third party still briefly processes the data — but for commercially sensitive material that falls short of the “must never leave our perimeter” threshold, it represents a pragmatic compromise. Penn calls this out explicitly: for data that is sensitive but still acceptable for brief third-party processing, a ZDR inference provider may be the right balance of privacy, performance, and cost.

Penn makes a practical point that reinforces this hybrid model. Even organisations committed to frontier cloud providers hit usage limits. In a [separate issue on local AI infrastructure](https://www.christopherspenn.com/category/almost-timely/), he documents the reality: the “you’ve used 97% of your quota” message arrives, reliably, in the middle of a critical project. Having open-weight models on standby, whether hosted privately or through a pay-as-you-go inference provider, isn’t just a cost play. It’s operational resilience.

### The Strategic Inversion

My reading of this shift suggests something more fundamental than a technology cycle. From 2008 to 2023, infrastructure was a commodity to be outsourced. The strategic layer was the application, the data model, the customer relationship. Infrastructure was “just” plumbing.

AI inverts this. When your competitive moat depends on proprietary knowledge, and that knowledge must flow through infrastructure to generate value, then infrastructure becomes the moat’s perimeter. Lose control of the infrastructure, and you lose control of the moat.

The cloud era’s defining trade-off was convenience for control. That trade-off was acceptable when the data flowing through cloud infrastructure was transactional — customer records, inventory systems, email. Generative AI changes the character of the data. What flows through AI infrastructure isn’t merely operational data; it’s distilled strategic intelligence — the reasoning patterns, competitive assessments, and proprietary frameworks that constitute an organization’s cognitive capital. The stakes of the convenience-for-control trade-off have escalated by an order of magnitude, and the calculus that justified it no longer holds.

This is the argument that should concern every C-suite executive, and it has nothing to do with nostalgia for on-premises hardware. The question is not “should we move back to our own servers?” The question is: “who controls the infrastructure through which our most valuable knowledge flows, and what are the terms of that control?”

The enterprise implications are measurable. Organizations evaluating this shift need to assess five dimensions: the sensitivity classification of data being processed through AI systems; the projected token expenditure at full deployment compared to amortised GPU ownership; the density of AI agents per employee and the per-role ROI threshold that justifies the cost; the competitive risk if model providers inadvertently absorb proprietary patterns; and the viability of a hybrid model that routes workloads by sensitivity tier.

### What This Means for the CMO

As I explored in previous issues of this newsletter, marketing functions are among the heaviest consumers of generative AI in the enterprise. We process brand strategy, competitive intelligence, pricing frameworks, customer segmentation models, and campaign performance data through AI systems daily. If any function should be alert to the data leakage question, it’s ours.

The agentic marketing organisation I’ve written about in The Agentic CMO — where AI agents handle research, drafting, analysis, and orchestration — will be among the first to hit the token economics wall. A marketing team running fifteen agents across content, analytics, media, and customer intelligence could face annual inference costs north of a million dollars on frontier cloud APIs alone. The open-weight alternative, routed through controlled infrastructure, could reduce that by an order of magnitude while simultaneously closing the data leakage aperture.

The practical implication for marketing leaders is at least threefold.

**First**, audit your current AI data flows. Map every point where proprietary marketing intelligence — brand strategy documents, competitive analysis, pricing models, customer segmentation — passes through a third-party AI endpoint. Quantify the exposure. **Second**, model your inference costs at full agent deployment, not pilot scale. The economics that work for three experimental agents collapse when you’re running thirty in production. **Third**, engage your CTO and CISO now on a tiered infrastructure strategy for AI workloads. Marketing cannot solve this alone, but marketing can — and should — be the function that forces the conversation, because we are generating the highest volume of sensitive AI interactions in most enterprises.

This is a strategic decision that is arriving faster than most transformation roadmaps anticipate.

The pendulum doesn’t swing back, it just swings laterally and forward to something completely new: AI-native private compute, where the value of infrastructure is measured not in uptime percentages but in the confidentiality and cost-efficiency of the intelligence it produces. The on-prem of 2026 looks nothing like the server rooms of the previous era — it’s open-weight models on Apple silicon, private GPU clusters managed as cognitive infrastructure, and hybrid routing policies that treat data sensitivity as a first-class architectural constraint.

Infrastructure is strategic again. The executives who recognize this earliest — who treat AI infrastructure as a board-level question rather than an IT procurement decision — will build the most defensible organizations of the next decade.

*What is your current AI infrastructure strategy — fully cloud, hybrid, or moving toward private compute? How are you modelling token costs at scale?*

## Follow me
That’s all for this week. To keep up with the latest in generative AI and its relevance to your digital transformation programs, follow me on LinkedIn or subscribe to this newsletter.

*Disclaimer: The views and opinions expressed in Chronicles of Change and on my social media accounts are my own and do not necessarily reflect the official policy or position of S&P Global.*
