# AWS AI Practitioner study plan

AWS Certified AI Practitioner (AIF-C01) · 4 weeks, Mon Dec 28, 2026 to Sun Jan 24, 2027 · facts checked Dec 24, 2026

**Retake plan.** Your Dec 17 attempt scored 575, and 700 is needed to pass. The score report marked Domains 1, 2, 3 and 5 as Needs Improvement and Domain 4 (Responsible AI) as Meets Competencies. So this plan cuts Domain 4 to a short refresher and gives that time to Domain 3, the biggest domain at 28%, and to Domain 5. AWS says section results are less reliable than the total score, so every domain is still covered.

## How the plan works

- **Time:** about 1 hour on weekdays and one longer session of 2.5 to 3 hours on Saturday. Sunday is a short self-check or rest. That comes to roughly 8 hours a week and about 30 hours in total.
- **Shape:** weeks 1 to 3 cover the domains, weighted by your Dec 17 results as well as the exam weights. Domain 3 gets about a week and a half, Domain 5 gets most of week 3, and Domain 4 gets one short refresher. Week 4 is a final review with practice questions.
- **Cost:** everything in weeks 1 to 3 is free on AWS Skill Builder. The only paid items are the full-length Official Practice Exam and Pretest, which are optional.
- **Exam date:** the plan assumes you resit in the week of Jan 25, 2027. AWS allows a retake 14 days after the first attempt, so any date from Dec 31 is open. If you pick a date or a different number of hours, the weeks can be stretched or squeezed.

| Week | Dates | Focus | Dec 17 result |
| --- | --- | --- | --- |
| 1 | Dec 28 to Jan 3 | Baseline test, Domain 1 (20%) and Domain 2 (24%) | Both Needs Improvement |
| 2 | Jan 4 to Jan 10 | Domain 3 part 1 (28%): model choice, RAG, prompts | Needs Improvement |
| 3 | Jan 11 to Jan 17 | Domain 3 part 2, Domain 5 (14%), short Domain 4 (14%) refresher | D3 and D5 Needs Improvement, D4 Meets Competencies |
| 4 | Jan 18 to Jan 24 | Final review and practice | All |

## Exam logistics

From the official exam guide and the AWS certification page:

- **Questions:** 65 in total. 50 are scored and 15 are unscored test questions that you can’t tell apart.
- **Time:** 90 minutes.
- **Passing score:** 700 on a scale of 100 to 1,000. Scoring is compensatory, so you need to pass the exam overall, not each domain.
- **Question types:** multiple choice (one right answer out of four) and multiple response (two or more right answers out of five or more).
- **Guessing:** unanswered questions count as wrong and there is no penalty for guessing, so answer every question.
- **Cost:** 100 USD. AWS’s pricing page lists extra costs, including foreign exchange rates.
- **Where:** a Pearson VUE test centre or an online proctored exam from home.
- **Who it’s for:** up to 6 months of exposure to AI and ML on AWS. You use AI services rather than build them. AWS also recommends knowing core services like EC2, S3, Lambda, Bedrock and SageMaker AI, the shared responsibility model, IAM and how AWS pricing works.

## Week 1: Fundamentals of AI, ML and GenAI (Dec 28 to Jan 3)

**Goal:** take a baseline test, then be able to explain core AI, ML and GenAI terms and match common use cases to AWS AI services.

- **Mon Dec 28:** sign in to Skill Builder. Skim the exam guide’s domain pages. Watch the Exam Prep Plan Overview (15 min) and the Exam Prep Overview (5 min).
- **Tue Dec 29:** take the free Official Practice Question Set (20 questions) as a baseline. Note which questions you missed and which domain each is from. Don’t worry about the score yet.
- **Wed Dec 30:** course: Fundamentals of Machine Learning and Artificial Intelligence (1 hr).
- **Thu Dec 31:** course: Exploring Artificial Intelligence Use Cases and Applications (1 hr).
- **Fri Jan 1:** public holiday, so rest or catch up.
- **Sat Jan 2 (long session):** Domain 1 Review (1 hr 30) and the course Developing Machine Learning Solutions (1 hr).
- **Sun Jan 3:** course: Developing Generative Artificial Intelligence Solutions (1 hr). Then Domain 2 Review (1 hr 30), or move it to Monday of week 2.

Key topics from the guide: AI vs ML vs deep learning vs GenAI vs agentic AI; supervised, unsupervised and reinforcement learning; batch, real-time, asynchronous and serverless inference; regression, classification and clustering; when AI is the wrong tool; SageMaker AI, Transcribe, Translate, Comprehend, Lex and Polly; the ML lifecycle and MLOps; accuracy, precision, recall and F1. For GenAI: tokens, chunking, embeddings, vectors, transformers, foundation models, diffusion models, token-based pricing, hallucinations and nondeterminism, and the AWS GenAI services (Bedrock, SageMaker JumpStart, Amazon Quick, Kiro, Strands Agents, Bedrock AgentCore).

**Self-check (Sunday, 20 min).** Answer from memory, then check:

1. What is the difference between supervised and unsupervised learning? Give one example of each.
2. Which AWS service would you use to turn speech into text, and which to build a chatbot?
3. When is ML not a good choice for a problem?
4. What are tokens and embeddings, and why do tokens affect cost?
5. Name two weaknesses of GenAI that a business should plan for.
6. What is the difference between precision and recall?

## Week 2: Foundation models, part 1 (Jan 4 to Jan 10)

**Goal:** Domain 3 is the biggest domain (28%) and needed improvement on Dec 17, so it gets this week and part of next. This week, be able to choose a model and choose between prompt engineering, RAG and fine-tuning.

- **Mon Jan 4:** Domain 2 Review (1 hr 30) if you didn’t finish it on Sunday. Otherwise start the next item.
- **Tue Jan 5:** course: Essentials of Prompt Engineering (1 hr).
- **Wed Jan 6:** course: Optimizing Foundation Models (1 hr). It covers RAG, vector databases, agents and fine-tuning.
- **Thu Jan 7:** read about Amazon Bedrock Knowledge Bases, Guardrails and Prompt Management in the AWS documentation (1 hr).
- **Fri Jan 8:** write a one-page comparison of prompt engineering, RAG, fine-tuning, distillation and pre-training: what each costs and when to use it.
- **Sat Jan 9 (long session):** Domain 3 Review (1 hr 30). Then redo the Domain 3 questions from the practice set and reread the explanation for any you miss.
- **Sun Jan 10:** self-check.

Key topics from the guide for this week: picking a model (cost, modality, latency, context length, prompt caching); temperature and other inference settings; RAG and where embeddings are stored (OpenSearch Service, Aurora, Neptune, RDS for PostgreSQL); the cost of pre-training vs fine-tuning vs in-context learning vs RAG vs distillation; zero-shot, few-shot and chain-of-thought prompts and prompt templates; prompt injection, poisoning, hijacking and jailbreaking; Bedrock Prompt Management.

**Self-check (Sunday, 20 min):**

1. A company wants answers grounded in its own documents without retraining a model. Which approach and which Bedrock feature fit?
2. Rank pre-training, fine-tuning, RAG and prompt engineering from cheapest to most expensive.
3. What does raising the temperature do to a model’s answers?
4. What is the difference between zero-shot, few-shot and chain-of-thought prompting?
5. Name two AWS services that can store vector embeddings.
6. Name two prompt attacks and one way to reduce the risk.

## Week 3: Foundation models part 2, security and governance (Jan 11 to Jan 17)

**Goal:** finish Domain 3 (training, fine-tuning, evaluation and agents) and close the gap on Domain 5, which also needed improvement. Domain 4 met the standard on Dec 17, so it gets one short refresher on Saturday.

- **Mon Jan 11:** Domain 3 training topics: instruction tuning, domain adaptation, transfer learning, continuous pre-training, distillation and RLHF. Reread that part of Optimizing Foundation Models (1 hr).
- **Tue Jan 12:** Domain 3 evaluation: make flashcards for ROUGE, BLEU, BERTScore, LLM-as-a-judge, human evaluation, benchmark datasets and Bedrock Model Evaluation, plus business metrics like task completion rate and cost per interaction.
- **Wed Jan 13:** Domain 3 agents: read AWS’s pages on Bedrock AgentCore, Strands Agents and the Model Context Protocol (MCP), which are new in the current guide (1 hr).
- **Thu Jan 14:** course: Security, Compliance, and Governance for AI Solutions (1 hr).
- **Fri Jan 15:** make a one-page table of security and governance services: IAM, Macie, PrivateLink, Config, Inspector, Artifact, CloudTrail, Trusted Advisor, Bedrock Guardrails and SageMaker Model Cards. Write what each one does in one line.
- **Sat Jan 16 (long session):** Domain 5 Review (1 hr 30). Then the Domain 4 refresher, about 45 minutes: skim the Domain 4 Review or reread the guide’s Domain 4 page and your notes.
- **Sun Jan 17:** self-check.

Key topics from the guide: fine-tuning methods and preparing data for them; evaluating RAG apps, agents and workflows; IAM, encryption at rest and in transit, Macie, PrivateLink and the shared responsibility model; prompt injection and data leakage; grounding to reduce hallucinations; data lineage, residency and retention; Config, Inspector, Artifact, CloudTrail and Trusted Advisor; the Generative AI Security Scoping Matrix. For the Domain 4 refresher: bias and fairness, overfitting vs underfitting, transparent and explainable models, Guardrails and Model Cards.

**Self-check (Sunday, 20 min):**

1. When would you choose fine-tuning over RAG?
2. Which metric is used to judge summaries, and which is used to judge translation?
3. What is an AI agent, and what does Bedrock AgentCore give you?
4. Which service finds sensitive personal data in S3?
5. Which service records API calls for auditing, and which one gives you AWS compliance reports?
6. Under the shared responsibility model, what does the customer secure when using Bedrock?
7. Domain 4 refresher: what is the difference between overfitting and underfitting, and what do Bedrock Guardrails do?

## Week 4: Final review and practice (Jan 18 to Jan 24)

**Goal:** find and fix your weak spots, and walk in with a plan for the 90 minutes.

- **Mon Jan 18:** retake the Official Practice Question Set. It uses the same 20 questions in a new order, so treat it as a check on the explanations, not as a true score.
- **Tue Jan 19 and Wed Jan 20:** rewatch the Domain Review sections for Domain 3 and Domain 5, or for whichever two domains went worst in your self-checks.
- **Thu Jan 21:** read the exam guide’s in-scope services list and make sure you can say what each AI-related service does in a sentence.
- **Fri Jan 22:** watch the Exam Prep Summary (5 min) and go through all your flashcards.
- **Sat Jan 23 (long session):** a timed 90-minute practice. The full-length Official Practice Exam needs a Skill Builder subscription, which I didn’t price. Without it, redo all four weekly self-checks and the question set against a timer.
- **Sun Jan 24:** rest, or a light pass through your flashcards.
- **Before the exam:** book your retake with Pearson VUE (centre or online). For an online exam, check the room, webcam and ID rules ahead of time.

Exam-day tips: answer every question since guessing costs nothing, flag hard ones and come back, and read multiple-response questions carefully for how many answers they want.

## Resources (all checked on Dec 24, 2026)

Official guide and exam page:

- [Exam guide (AIF-C01)](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html), with pages for [Domain 1](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain1.html), [Domain 2](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain2.html), [Domain 3](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain3.html), [Domain 4](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain4.html) and [Domain 5](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain5.html)
- [AWS Certified AI Practitioner page](https://aws.amazon.com/certification/certified-ai-practitioner/) for cost, length and booking
- [Exam pricing and policies](https://aws.amazon.com/certification/policies/before-testing/)

Free on AWS Skill Builder:

- [AIF-C01 exam prep hub](https://skillbuilder.aws/category/exam-prep/ai-practitioner-AIF-C01), which lists every item below
- [Official Practice Question Set](https://skillbuilder.aws/learn/4URFGY63KV/official-practice-question-set-aws-certified-ai-practitioner--aifc01--english/FVG43Y1PAX), 20 questions, marked Free
- [Domain 1 Review](https://skillbuilder.aws/learn/G74NXHMDQB/domain-1-review-aws-certified-ai-practitioner--aifc01--english/GMVR9CDHYQ), marked Free. [Domain 2](https://skillbuilder.aws/learn/A5BTA8V17V/domain-2-review-aws-certified-ai-practitioner--aifc01--english/9Z2JWYRWSC), [Domain 3](https://skillbuilder.aws/learn/21ZW5BHEQG/domain-3-review-aws-certified-ai-practitioner--aifc01--english/RB2BVTHFPC), [Domain 4](https://skillbuilder.aws/learn/KDAEWBSPCG/domain-4-review-aws-certified-ai-practitioner--aifc01--english/YT23HUB5YB) and [Domain 5](https://skillbuilder.aws/learn/9Q5Y91H453/domain-5-review-aws-certified-ai-practitioner--aifc01--english/VQUGJZ6W7K) Reviews carry no Subscription tag on the hub
- [AWS Artificial Intelligence Practitioner Learning Plan](https://skillbuilder.aws/learning-plan/G8ENMJ5QBE/aws-artificial-intelligence-practitioner-learning-plan/SU2A1EJM1A), eight 1-hour courses used in weeks 1 to 3. It was last updated in April 2025, so it may not cover the newer agent topics; the Domain Reviews were updated in 2026
- [Exam Prep Plan Overview](https://skillbuilder.aws/learn/ZWSD22MDDU/exam-prep-plan-overview-aws-certified-ai-practitioner-aifc01--english/28AX3C3UHZ), [Exam Prep Overview](https://skillbuilder.aws/learn/MTFGB6VC17/exam-prep-overview-aws-certified-ai-practitioner--aifc01--english/R6VBW5VG8R) and [Exam Prep Summary](https://skillbuilder.aws/learn/DGYBGZK1TW/exam-prep-summary-aws-certified-ai-practitioner--aifc01--english/E8PWX42F32)

Marked Subscription on the hub (optional): the Official Pretest, the Official Practice Exam, the Domain 1 to 5 Practice courses and the SimuLearn labs.
