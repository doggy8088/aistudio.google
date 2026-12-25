# The Ministry of Digital Transformation of Ukraine revolutionizes government services with Gemini 2.0 Flash

Diia is an online platform and app developed by the Ministry of Digital Transformation of Ukraine, offering over 23 million citizens digital access to 33 essential government documents—including ID cards, driver's licenses, and passports—and more than 150 services covering everything from traffic tickets to taxes. The platform’s next phase is an AI-powered transformation: Diia.AI, an agent designed to proactively offer services and eliminate bureaucracy. The team chose Gemini 2.0 Flash to build it due to its superior cost-efficiency and performance, and to host it via Vertex AI for maximum data security.

## Making government services accessible to over 23 million Ukrainian citizens

Diia helps make government services accessible to everyone, regardless of technical literacy or familiarity with complex processes. Dmytro Ovcharenko, CTO at the WINWIN AI Center of Excellence and AI CTO at the Ministry of Digital Transformation of Ukraine, noted, “Our goal is to make Diia accessible and useful to everyone, from students to entrepreneurs to pensioners.” Integrating agentic AI into the platform would aid citizens in navigating both Diia and complex government forms and processes. Supporting a model of this magnitude in-house, however, was not feasible. After evaluating several cloud-based options, the team determined that Gemini 2.0 Flash would be the ideal solution for performance, scalability, and cost. The model needed to not only excel in conversational Ukrainian but also understand and generate complex legal and administrative phrasing. To ensure accuracy, it used Retrieval-Augmented Generation (RAG) to access a constantly updated, validated knowledge base built from official Diia sources.

> “Other high-performance, API-based models were financially prohibitive. Gemini 2.0 Flash showed really great results, delivering the speed and intelligence we needed at a cost that made the project viable.”

- Dmytro Ovcharenko CTO at the WINWIN AI Center of Excellence and AI CTO at the Ministry of Digital Transformation of Ukraine

Within the first day of its launch, over 4,000 unique users engaged with Diia.AI, sending over 20,000 messages. Nearly a quarter of the income certificates delivered that day—a highly requested document—were processed through conversations with the AI assistant. Within two weeks, over 20,000 users had sent 64,000 messages, indicating rapid platform adoption.

## Creating an “airlock”: government-grade data security with Vertex AI

Given the agent would be handling Personally Identifiable Information (PII), security and privacy was top priority. Hosting the model on Google’s [Vertex AI](https://cloud.google.com/products/agent-builder?hl=en) platform delivered the necessary government-grade security. “We absolutely could not use any service that would train its models on our users' queries,” said Ovcharenko, adding, “The assurance that our data would not be used for training was something that other solutions could not offer with the same level of confidence.”The team needed to create an “airlock” between the user’s data and the AI model so the model could work without ever processing raw PII. To handle questions involving PII, they created a unique backend architecture on [FastAPI](https://fastapi.tiangolo.com/) and Python, using [LangGraph](https://www.langchain.com/langgraph) for orchestration.

Ovcharenko noted that Gemini helped deliver a service that was previously “impossible to automate”. Response times come in under the Ministry’s strict sub-2-second Time to First Token (TTFT) target to ensure Diia.AI feels naturally responsive and conversational. The process capitalized on the Gemini model’s speed and excellent Ukrainian understanding to create a highly secure experience without ever coming into contact with raw PII.

## Broadening features beyond chat

The team plans to further refine Diia.AI and integrate it into Diia’s mobile app to further broaden its accessibility. They also have plans to expand the amount of services Diia.AI can offer and introduce new features built with Gemini beyond the chat agent. “This is just the beginning,” said Dmytro. “We're not just building an app; we’re building the future of public service.”

### AUTHORS
