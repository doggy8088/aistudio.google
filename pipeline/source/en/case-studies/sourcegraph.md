# Supercharging AI coding assistants with Gemini Models’ long context

One of the most exciting frontiers in the application of long context windows is code generation and understanding. Large codebases require a deep understanding of complex relationships and dependencies, something traditional AI models struggle to grasp. By expanding the amount of code with large context windows, we can unlock a new level of accuracy and usefulness in code generation and understanding. We partnered with Sourcegraph, the creators of the [Cody AI coding assistant](https://sourcegraph.com/cody) that supports LLMs like [Gemini 1.5 Pro and Flash](https://sourcegraph.com/blog/cody-vscode-1.22.0-release), to explore the potential of long context windows in real-world coding scenarios. Sourcegraph's focus on integrating code search and intelligence into AI code generation, and successful deployment of Cody to enterprises with large, complex codebases such as Palo Alto Networks and Leidos, made them the ideal partner for this exploration.

## Sourcegraph's approach and results

Sourcegraph compared Cody's performance with a 1M token context window (using Google's Gemini 1.5 Flash) against its production version. This direct comparison allowed them to isolate the benefits of expanded context. They focused on technical question answering, a crucial task for developers working with large codebases. They used a dataset of challenging questions that required deep code understanding. The results were striking. Three of Sourcegraph's key benchmarks—Essential Recall, Essential Concision, and Helpfulness—demonstrated significant improvements when using the longer context. Essential recall: The proportion of crucial facts in the response increased substantially. Essential concision: The proportion of essential facts normalized by response length also improved, indicating more concise and relevant answers. Helpfulness: The overall helpfulness score, normalized by response length, significantly increased, indicating a more user-friendly experience.

![Bar graph showing quality improvement between Code base and Cody with Gemini 1.5 Flash](https://ai.google.dev/static/images/showcase/sourcegraph/quality-improves-with-longuer-context.jpg)

Furthermore, the use of long-context models drastically reduced the overall hallucination rate (the generation of factually incorrect information). The hallucination rate decreased from 18.97% to 10.48%, a significant improvement in accuracy and reliability.

![Bar graph showing hallucination rate difference between Code base and Cody with Gemini 1.5 Flash](https://ai.google.dev/static/images/showcase/sourcegraph/hallucination-decreases-with-layered-context.jpg)

## Tradeoffs and future direction

While the benefits of long context are significant, there are tradeoffs. The time to first token increases linearly with the length of the context. To mitigate this, Sourcegraph implemented a prefetching mechanism and a layered context model architecture for model execution state caching. With Gemini 1.5 Flash and Pro long-context models, this optimized the time to first token from 30-40 seconds to around 5 seconds for 1MB contexts – a considerable improvement for real-time code generation and technical assistance. This collaboration showcases the transformative potential of long-context models in revolutionizing code understanding and generation. We're excited to partner with companies like Sourcegraph to continue to unlock even more innovative applications and paradigms with large context windows. To dive deeper into Sourcegraph's detailed evaluation methodologies, benchmarks, and analysis, including illustrative examples, don't miss their [in-depth blog post](https://sourcegraph.com/blog/towards-infinite-context-for-code).

### AUTHORS
