# AgentChat vs LangChain vs LangGraph

These tools overlap, but they optimize for different shapes of application.

## The Short Version

| Tool | Best mental model | Use it when |
|---|---|---|
| AutoGen AgentChat | A conversation among agents | Distinct agents need to collaborate, debate, review, or hand work to each other |
| LangChain | A library of LLM application components | You need prompts, models, tools, loaders, retrieval, and straightforward chains |
| LangGraph | A stateful workflow graph | You need durable state, explicit branches, retries, checkpoints, or human approval |

## What AgentChat Actually Is

AgentChat is AutoGen's high-level API for creating agents and teams. It provides:

- `AssistantAgent` for model-backed agents with tools and memory
- team patterns such as round-robin and selector-based group chats
- typed messages and streamed agent events
- termination conditions for bounded conversations
- component serialization that AutoGen Studio can load

Its natural abstraction is: **agents send messages until the task terminates**.

## What LangChain Actually Is

LangChain is primarily an integration and composition library. It is strong at:

- model and provider integrations
- document loaders, text splitting, embeddings, and retrievers
- tool wrappers and prompt templates
- straightforward pipelines and structured output

Its natural abstraction is: **compose reusable LLM application components**.

LangChain alone is usually enough for a chatbot, extraction pipeline, summarizer,
or basic RAG application. Adding multiple agents to those problems often adds
latency and failure modes without improving the result.

## What LangGraph Actually Is

LangGraph is an orchestration framework built around a state graph. It is strong at:

- explicit nodes and transitions
- conditional branching and deterministic routing
- durable checkpoints and resumable execution
- human-in-the-loop interrupts
- retries and long-running workflows

Its natural abstraction is: **update shared state while moving through a graph**.

## Do You Specifically Have To Use AgentChat?

No. For many production applications, LangGraph is the better choice because
the workflow is easier to inspect and control.

Choose AgentChat when all of these are true:

1. The roles are genuinely distinct, such as planner, implementer, and reviewer.
2. The order of collaboration may be decided dynamically.
3. The conversation between roles is useful output or useful debugging evidence.
4. You can define a hard termination rule and tolerate model-driven routing.

Choose LangGraph when any of these dominate:

1. The business process has known steps and branches.
2. Execution must resume after failure or human approval.
3. You need precise ownership of state and predictable transitions.
4. Auditing and operational control matter more than conversational flexibility.

Choose LangChain without LangGraph when the application is mostly a simple
pipeline or RAG flow.

## Recommendation For This Course Project

AgentChat fits the learning-coach demo because planner and reviewer are distinct
roles and seeing their exchange is educational. For a production learning
platform with enrollment state, approvals, retries, and durable progress,
LangGraph would probably be the stronger orchestration layer.

