# Agentic_Prompt_Improver

We built a system that helps convert informal construction-related messages—like “rain delay excusable or not?”—into clear, professional, and legally structured prompts. The core idea is to use LLM like GPT-4 to do this rewriting intelligently.
with help of libraries - langChain and streamlit (UI)

**User Interface (via Streamlit):**

Prompts the user to enter their OpenAI API key securely.
Displays a text box where the user types an informal construction-related prompt.
Shows a “Rewrite Prompt” button to trigger the logic.

**System Prompt:**

A well-crafted instruction is sent to GPT-4, telling it to:
Act like a legal assistant.
Understand and rephrase informal inputs.
Include references to contract clauses, legal justifications, or entitlement.
Stay concise and formal.

**Model Interaction (via LangChain):**

ChatPromptTemplate combines the system instruction + user message.
ChatOpenAI connects to GPT-4 using the user’s API key.
The final output is parsed as plain text using StrOutputParser.

**Output Display:**

The rewritten prompt is shown clearly below the input box once processed.
