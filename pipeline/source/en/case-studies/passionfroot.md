# Passionfroot scales creator marketing ~5x faster using Gemini 2.5 Flash

Creator marketing in sectors like B2B SaaS, AI, and fintech is effective but difficult to scale. Unlike performance marketing, managing creator partnerships often involves manual processes and hands-on relationship management. Passionfroot, a creator marketplace connecting brands with creators in emerging tech industries, addresses this complexity by streamlining discovery, outreach, booking, payments and results reporting. To help marketers design and launch effective creator marketing campaigns, Passionfroot developed an AI Campaign Strategist powered by Gemini 2.5 Flash.

## Automating campaign strategy with an AI agent

Marketers often face a "blank page problem" when initiating creator campaigns: identifying suitable creators, defining ad types, and allocating budgets. Passionfroot developed its AI Campaign Strategist to automate this process and help marketers scale their efforts. The AI agent uses Gemini models to generate tailored creator marketing campaigns based on specific audience and growth targets. It provides recommendations on creators, budget allocation, content placements and estimates expected CPM and engagement. Passionfroot needed a model capable of understanding the nuances of effective creator marketing to guide the agent's strategy.

## Optimizing for latency and instruction following with Gemini 2.5 Flash

When developing the Strategist, Passionfroot required a model that offered low latency, precise instruction following, and cost-effective performance. Their workflow involves multiple sequential prompts to fulfill a single user request, making speed critical. The team evaluated several advanced models, including Gemini 2.5 Pro. After prompt engineering, they determined that Gemini 2.5 Flash provided exceptional results while significantly reducing latency. "There is no other model that gets even close to the intelligence/latency of Gemini 2.5 Flash," said Lorenzo De Nobili, Co-Founder and CTO of Passionfroot. The implementation uses the Vercel AI SDK and relies heavily on structured output (generateObject). Instead of a chat-based interface, Gemini’s structured responses directly control the application’s user interface. The AI Campaign Strategist workflow involves three key steps: **Strategy generation:** Gemini identifies ideal channels, placement types, and budget allocations based on the marketer’s input. **Creator matching:** Agentic retrieval-augmented generation (RAG) retrieves and evaluates the most relevant creators based on topical relevance. **Inventory analysis:** The inventory of selected creators is analyzed, and the AI agent selects the top-performing product based on expected ROI.

## Launching creator partnerships ~5x faster

The implementation of the Gemini-powered AI Campaign Strategist has delivered measurable improvements in efficiency and growth for Passionfroot’s customers. Brands using the AI strategist launch partnerships ~5x faster than brands who manage partnerships manually. This reduction in friction has enabled Passionfroot’s marketing partners to triple their growth within the first three months of running creator marketing on the platform. "Our campaign strategist would have simply not been possible without AI," De Nobili noted. "It’s incredible to be able to teach a computer about creator marketing so that it can act as a creator marketing expert to provide 1-1 advice to our users."

## Future development

Passionfroot plans to enhance the AI Campaign Strategist by performing deeper analysis of creator content, including assessing tone of voice and delivery style. They are also integrating ROI data from collaborations to further refine the agent’s recommendations. By combining Gemini’s capabilities with proprietary data, Passionfroot aims to provide sophisticated, data-driven insights for creator marketing. To explore how Gemini models can streamline your workflows, review our [API documentation](https://aistudio.google.com/docs). *Performance metrics were provided by developers and not independently confirmed by Google.*

### AUTHORS
