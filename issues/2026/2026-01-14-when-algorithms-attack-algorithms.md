---
title: When Algorithms Attack Algorithms
description: What OpenAI’s Red Team Reveals About Agentic Security
date: '2026-01-14'
date_source: substack
author: Francesco Federico
publication: Chronicles of Change
slug: when-algorithms-attack-algorithms
url: https://www.francescofederico.com/newsletter/when-algorithms-attack-algorithms
substack_url: https://chroniclesofchange.substack.com/p/when-algorithms-attack-algorithms
word_count: 830
licence: CC-BY-4.0
---

# When Algorithms Attack Algorithms

*What OpenAI’s Red Team Reveals About Agentic Security*

By Francesco Federico · Chronicles of Change · 2026-01-14 · [Read on francescofederico.com](https://www.francescofederico.com/newsletter/when-algorithms-attack-algorithms)

![Image](https://substackcdn.com/image/fetch/$s_!7z3Q!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fd3979e57-c9f9-46fd-8c5c-b2d1962b2949_1920x1080.png)

OpenAI [recently disclosed](https://openai.com/index/hardening-atlas-against-prompt-injection/) that their browser-based AI agent was vulnerable to an attack where a malicious email could manipulate it into sending a resignation letter to the user’s CEO. The attacker wasn’t a nation-state hacker or a criminal syndicate—it was OpenAI’s own AI, trained specifically to discover such exploits before adversaries could. This disclosure marks a significant inflection in how we must conceptualise security for autonomous systems: the threat model has fundamentally shifted from protecting data to protecting agency.

## Focus On: The Arms Race Inside Your Browser

The proliferation of browser agents—AI systems that don’t merely answer questions but take consequential action—has expanded the attack surface for prompt injection in ways that demand strategic attention.

Prompt injection, for those unfamiliar with the term, occurs when malicious instructions are hidden within content that an AI system processes—a webpage, an email, a document. The AI, unable to distinguish between legitimate user commands and hostile embedded text, follows the malicious instruction as though it came from the user. Think of it as social engineering for machines: where a phishing email manipulates a human into clicking a dangerous link, a prompt injection manipulates an AI into executing an unauthorised action.

When a traditional chatbot hallucinates, the damage is reputational embarrassment. When an agentic system with access to your email, calendar, and corporate applications receives a malicious instruction embedded in a webpage, the consequences can include financial transactions, data exfiltration, or the resignation letter scenario OpenAI demonstrated.

Microsoft’s “open agentic web” announcements at Build 2025 accelerate this exposure. As I noted in our May coverage of that conference, we’re witnessing a rapid transition from human-directed AI to human-governed AI—systems operating with significant autonomy within defined boundaries. The Model Context Protocol standardisation creates interoperability across agents, which represents both efficiency gains and standardised attack patterns for adversaries to exploit.

### From Reactive Patching to Proactive Hardening

OpenAI’s approach inverts traditional security methodology. Rather than waiting for vulnerabilities to manifest in production—the reactive model that has characterised cybersecurity for decades—they’ve deployed reinforcement learning to train an automated attacker that probes their own systems continuously. The attacker receives privileged access to the defender’s reasoning traces, iterates on failed exploits, and surfaces novel attack patterns that human red teams had not identified.

My reading of this development is that it signals the maturation of agentic AI security from afterthought to architectural requirement. For procurement decisions, this has immediate implications: vendor security capabilities—particularly evidence of adversarial testing programmes—should become evaluation criteria alongside functional specifications and compliance certifications. The absence of such programmes should raise questions about a vendor’s commitment to security at the velocity that agentic systems demand.

### Embedded Governance, Not External Checkpoints

In our coverage of governance for autonomous marketing systems, I argued that traditional oversight models fail at agent decision velocity. You cannot manually approve thousands of decisions per minute. OpenAI’s mitigation strategy validates this principle: they combine model-level hardening through adversarial training with system-level controls including confirmation dialogs and comprehensive audit trails.

This layered architecture represents what successful organisations have discovered across domains—governance through embedded intelligence rather than external checkpoints. Your agents must comprehend and apply security principles contextually, not merely follow static rules that clever adversaries will circumvent. The confirmation prompt for high-stakes actions represents the human layer of a defence-in-depth architecture; the model handles routine defence while humans handle verification for consequential decisions.

### The Permanence of the Prompt Injection Challenge

Perhaps the most strategically significant aspect of OpenAI’s disclosure is their framing: they compare prompt injection to “ever-evolving online scams that target humans”—a problem to be continuously managed rather than definitively solved. This honest assessment contrasts sharply with vendor tendencies toward security theatre.

For enterprise leaders, this reframes security investment from capital expenditure to operational discipline. You don’t deploy a solution and move on; you maintain a capability that evolves alongside the threat landscape. This has budget implications (ongoing security operations rather than one-time implementation), talent implications (security expertise embedded within AI teams), and vendor management implications (service-level agreements around update frequency and vulnerability disclosure).

The organisations that will succeed in the agentic era are those that recognise security as continuous practice rather than deployment milestone. Every AI agent represents a potential attack vector—and every attack vector that your vendors aren’t actively probing is one that adversaries eventually will.

What governance criteria should you require when evaluating agentic AI vendors? And how would you redesign your organisation’s AI oversight to embed security principles into agent architecture rather than layering controls externally?

## Follow Me

To keep up with the latest in generative AI and its relevance to your digital transformation programs, follow me on LinkedIn or subscribe to this newsletter.

Disclaimer: The views and opinions expressed in Chronicles of Change and on my social media accounts are my own and do not necessarily reflect the official policy or position of S&P Global.
