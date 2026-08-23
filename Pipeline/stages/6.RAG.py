import json
import os

from langchain_ollama import OllamaLLM
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings



# =====================================================
# Base Paths
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)


RAG_DIR = os.path.join(
    BASE_DIR,
    "RAG"
)


RAG_CONTEXT_PATH = os.path.join(
    RAG_DIR,
    "ragContext",
    "rag_context.json"
)


VECTOR_STORE_PATH = os.path.join(
    RAG_DIR,
    "vector_store"
)



# =====================================================
# Validate Files
# =====================================================

if not os.path.exists(RAG_CONTEXT_PATH):

    raise FileNotFoundError(
        f"Missing RAG context: {RAG_CONTEXT_PATH}"
    )


if not os.path.exists(VECTOR_STORE_PATH):

    raise FileNotFoundError(
        f"Missing vector store: {VECTOR_STORE_PATH}"
    )



# =====================================================
# Load Incident Context
# =====================================================

with open(
    RAG_CONTEXT_PATH,
    "r"
) as f:

    incident_context = json.load(f)



# =====================================================
# Load Embedding Model
# =====================================================

print("Loading embedding model...")


embedding_model = HuggingFaceEmbeddings(

    model_name=
    "sentence-transformers/all-MiniLM-L6-v2"

)



# =====================================================
# Load FAISS Vector Store
# =====================================================

print("Loading knowledge base...")


vector_db = FAISS.load_local(

    VECTOR_STORE_PATH,

    embedding_model,

    allow_dangerous_deserialization=True

)


print("Knowledge base loaded")



# =====================================================
# Load Ollama LLM
# =====================================================

print("Loading Mistral...")


llm = OllamaLLM(

    model="mistral:7b",

    temperature=0

)


print("Mistral ready")



# =====================================================
# Conversation Memory
# =====================================================

chat_history = []



# =====================================================
# RAG Function
# =====================================================

def ask_rag(question):


    # ---------------------------------------------
    # Retrieve company guidelines
    # ---------------------------------------------

    documents = vector_db.similarity_search(

        question,

        k=4

    )


    retrieved_context = "\n\n".join(

        [

            doc.page_content

            for doc in documents

        ]

    )



    # ---------------------------------------------
    # Previous conversation
    # ---------------------------------------------

    history_text = ""


    for item in chat_history[-5:]:

        history_text += f"""

User:
{item["user"]}

Assistant:
{item["assistant"]}

"""



    # ---------------------------------------------
    # Prompt
    # ---------------------------------------------

    prompt = f"""

You are an Enterprise Incident Response Assistant for NIQ.

Your responsibility is to provide operational recovery decisions.

You have access to:

1. Current incident analysis
2. AI model predictions
3. NIQ operational guidelines



STRICT RULES:

1. Give direct operational answers when enough evidence exists.

2. Do not provide vague suggestions.

Avoid:
- "maybe investigate"
- "consider checking"
- "it could be"

unless information is missing.

3. Never invent:

- policies
- approvals
- system status
- recovery actions
- permissions

4. If required information is missing:

Clearly state:

"Missing information: <specific information>"

Do not guess.



CURRENT INCIDENT DATA:

{json.dumps(
    incident_context,
    indent=2
)}



NIQ KNOWLEDGE BASE:

{retrieved_context}



PREVIOUS CONVERSATION:

{history_text}



USER QUESTION:

{question}



Response format:

## Assessment

Describe the current situation using only available evidence.


## Evidence

List facts supporting the assessment.


## Recommended Action

Provide exact recovery steps.


## Approval Required

State if approval is required.


## Missing Information

Mention only if information is unavailable.



Answer:

"""



    response = llm.invoke(
        prompt
    )



    chat_history.append(

        {

            "user":
                question,


            "assistant":
                response

        }

    )


    return response



# =====================================================
# Chat Interface
# =====================================================

print("\n")
print("=" * 70)
print(" NIQ INCIDENT RESPONSE ASSISTANT ")
print("=" * 70)



print("\nCurrent Incident:")


try:

    print(

        incident_context
        ["ai_analysis"]
        ["root_cause_prediction"]
        ["incident_type"]

    )


except:

    print(
        "Incident information unavailable"
    )



print("\nType 'exit' to continue recovery pipeline\n")



# =====================================================
# Chat Loop
# =====================================================

while True:


    question = input(
        "User: "
    )


    if question.lower() in [

        "exit",

        "quit",

        "close"

    ]:


        print(
            "\nClosing RAG assistant..."
        )

        break



    answer = ask_rag(
        question
    )


    print("\nAssistant:")

    print(
        answer
    )


    print(
        "\n" + "-" * 70
    )