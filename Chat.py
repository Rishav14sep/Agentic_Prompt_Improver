import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Streamlit UI
st.title("🏗️ Construction Claims Prompt Rewriter")
st.write("Turn informal construction prompts into structured legal requests.")

# API Key input
api_key = st.text_input("Enter your OpenAI API key:", type="password")

# Function to rewrite prompt using LLM
def enhance_with_llm(llm, user_input: str) -> str:
    system_prompt = """
You are a legal assistant helping to rewrite informal construction claim prompts into clear, structured, and legally sound statements.

Your tasks:
- Understand the user's intent from the informal input
- Rewrite it formally
- Include references to contract clauses, entitlement basis, or legal justifications where applicable
- Be concise and professional

Examples:

User: eot due to material delay. how to justify?  
Rewritten: Please generate a formal justification for an Extension of Time (EOT) claim caused by delays in material delivery. Include contractual references, time impact analysis, and explanation of entitlement.

User: delay by subcontractor. what clause to use?  
Rewritten: Identify the relevant contractual clause applicable when a subcontractor’s delay impacts the project timeline. Provide legal justification and reference to the responsibilities of subcontractors.

User: cost overrun due to late drawings  
Rewritten: Draft a justification for a cost overrun claim citing delayed issuance of drawings. Include entitlement basis, timeline impacts, and reference relevant contract clauses.

User: rain delay excusable or not?  
Rewritten: Assess whether delays caused by unexpected rain qualify as excusable under the applicable construction contract. Reference standard clauses such as force majeure or weather-related provisions.

Now rewrite the following user input accordingly.
"""
    # Build LangChain prompt + LLM chain
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}")
    ])
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"input": user_input})


# Run app when API key is provided
if api_key:
    # Load the OpenAI LLM via LangChain
    llm = ChatOpenAI(openai_api_key=api_key, model="gpt-4", temperature=0.4)

    user_input = st.text_area("Enter your informal construction claim prompt:")

    if st.button("Rewrite Prompt"):
        if user_input.strip():
            with st.spinner("Rewriting..."):
                rewritten_prompt = enhance_with_llm(llm, user_input)
                st.subheader("📝 Rewritten Prompt:")
                st.write(rewritten_prompt)
        else:
            st.warning("Please enter a prompt before clicking the button.")
else:
    st.warning("Please enter your OpenAI API key to proceed.")
