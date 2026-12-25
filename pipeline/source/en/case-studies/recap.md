# How re:cap is building Capital Advisory with Gemini Managed Agents

[re:cap](https://www.re-cap.com/) is a Berlin-based fintech that arranges debt financing and provides a capital strategy and advisory platform to startups and SMEs across Europe. Its newest product, Capital Advisory, is designed to help founders and finance teams understand what financing they could realistically raise based on their business and financial data. At the center of the experience is a Gemini Managed Agent. It is one of several agents re:cap runs in production on Gemini Managed Agents.

Founders start with a Capital Readiness Assessment: re:cap researches their company, asks a few questions and calculates where they stand. Once they sign in, they can ask detailed follow-up questions about their results, financing options, and company financials. Those conversations are handled by Gemini Managed Agents, with access to re:cap's data through MCP and a set of skills the team developed specifically for Capital Advisory. For re:cap, this wasn't just a new architecture. The engineering team had already built the experience on another agent platform, giving them an opportunity to test two different implementations on the same workload.

## Testing Gemini Managed Agents on real customer questions

re:cap took 29 common customer questions from Capital Advisory that had run on their previous setup and replayed them using Gemini Managed Agents, in the same order. Gemini Managed Agents delivered fast, lower-cost answers grounded in live platform data. That works out to approximately **2.6× faster average responses, 5× faster slowest answers and 73% lower model costs** in the re:cap Capital Advisory Benchmark. Every answer stayed tied to live platform data across all 29 questions. These results are specific to re:cap's workload and implementation, rather than a general benchmark of the two platforms. Costs are at list prices. Advisory is where answer quality matters most, and Gemini Managed Agents delivered it faster and at lower cost.

| re:cap Capital Advisory Benchmark | Gemini Managed Agents (Gemini 3.7 Flash) | Previous managed agent implementation |
| --- | --- | --- |
| Mean answer time | 25.4 sec | 65.6 sec |
| Slowest answer | 46 sec | 236 sec |
| Mean cost per question | 6.0¢ (−73%) | 22.4¢ |
| Answer style | Concise (preferred by the team) | More detailed |

> “Agents are becoming how we run re:cap, both for our customers and for our own team. Gemini Managed Agents gave us the speed and cost to do that at high volume, and it works the way we already build: skills as files, shipped like the rest of our code.”

— Arne Zeising, CTO of re:cap

## Building a capital advisor that can work with customer data

Capital Advisory is designed to answer a fairly difficult question: given what re:cap knows based on the financial data of a company, what financing could that company realistically raise? re:cap didn't turn the entire product into a Managed Agent. The founder's journey has three stages, and each gives the model only as much freedom as the job needs, with a matching guardrail: **Research: an agent loop.** A founder enters their company website. Through ADK, Gemini chooses its next step from a fixed set of tools, such as Google Search, reading web pages, running code and re:cap's own research tools. It runs for every visitor, so it has to be thorough and fast. **Assessment: a fixed pipeline.** The founder answers a few guided questions. re:cap's own code calculates every number; Gemini only reads the answers and writes the summary, both in a fixed format. Speed and cost come first. **Advisory: an open conversation.** After the assessment, founders ask questions re:cap can't predict: why an option fits, what the alternatives are, or anything else in their account. This is the part built on Gemini Managed Agents. Answer quality comes first.

![Diagram of the three stages of Capital Advisory: Research uses the Gemini API and ADK with a fixed set of tools, Assessment uses the Gemini API with typed outputs, and Advisory uses Gemini Managed Agents scoped to one customer account.](https://www.gstatic.com/aistudio/case_studies/recap/recap-capital-advisory-journey.svg)

## One platform for customers and operations

In Capital Advisory, Gemini Managed Agents powers: **Deep dives on live financials:** revenue, liquidity and profitability analyses on the company's own bank and accounting data. **Work on the founder's own spreadsheets:** analyse an uploaded workbook or export re:cap data into it. **Data readiness in the conversation:** which inputs are missing or out of date, and how to fix them. Behind it, several operational agents run on the same platform, built the same way, each with its own skills and permissions. They classify inbound companies for the sales team, check the quality of a company's financial data, and draft company updates and support replies for a person to approve. Because all of these agents draw on one shared set of skills, an improvement made once reaches every agent that uses it.

## How the Managed Agent works

When a founder starts asking questions, re:cap starts a Gemini Managed Agents environment for their account. The agent can access re:cap's customer data through MCP, along with the skills re:cap has built for capital-advisory tasks. It is the same re:cap MCP server customers can already connect to their own AI agents, so Capital Advisory needed no separate data layer and reaches only the data the founder's own account can see. The founder doesn't leave re:cap or interact with a separate Gemini product.

![Architecture diagram: the founder chats in re:cap, which exchanges messages with Gemini Managed Agents. Each founder gets their own agent environment, built from an agent definition (model, skills and connectors) that CI syncs from GitHub, and it reads live company data through the same re:cap MCP server that founders can connect to their own AI agents.](https://www.gstatic.com/aistudio/case_studies/recap/recap-capital-advisory-architecture.svg)

The setup also works well with the way re:cap already develops agents internally. The team maintains its skills in a plugin-style directory structure, with instructions and shared knowledge stored as files. Gemini Managed Agents lets re:cap bring that structure into the agent's environment, rather than rebuilding every skill as a separate platform object. Three choices let re:cap put Capital Advisory in front of customers the day after the benchmark, and they work for any team running agents in production: **One definition per agent.** A single file names the agent's instructions, skills, tools and model, versioned like code. **Skills ship like code.** They live on GitHub, and CI updates every agent when one changes. **One environment per customer account.** The agent only ever sees that customer's data.

## Where Capital Advisory goes from here

The rollout is complete: every customer using Capital Advisory is now served by Gemini Managed Agents. The broader goal is to help founders understand financing options beyond the debt financing re:cap arranges. If debt isn't the right instrument, Capital Advisory helps the founder understand what else may fit.

> “Every founder should know what financing they can raise before they ask for it. Capital Advisory gives them that answer from their own data, whatever the right option turns out to be.”

— Arne Zeising, CTO of re:cap

Read the [Managed Agents documentation](https://aistudio.google.com/docs/agents) to start building with Gemini Managed Agents.

### AUTHORS
