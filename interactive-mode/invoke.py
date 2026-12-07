from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from prompts import LEARN_SYSTEM_PROMPT, BUILD_SYSTEM_PROMPT



SYSTEM_PROMPTS = {
    "Learn Mode": LEARN_SYSTEM_PROMPT,
    "Build Mode": BUILD_SYSTEM_PROMPT
}

conversation_history = {}

def create_learning_chain(mode, llm):
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPTS[mode]),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{user_input}")
    ])

    return prompt | llm

# Example initialization
# learn_chain = create_learning_chain("Learn Mode", llm)
# build_chain = create_learning_chain("Build Mode", llm)
