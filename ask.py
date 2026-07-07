import os
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

docs = []
for path in sorted(Path("corpus").glob("*.txt")):
    docs.append(f"--- From {path.name} ---\n{path.read_text()}")
corpus = "\n\n".join(docs)

question = "What did JD build for her master's capstone, and what was challenging about it?"

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=500,
    system=(
        "You are AskJordene, an assistant that answers questions about "
        "Jordene Downer's professional background. Answer using ONLY the "
        "documents below. If the answer isn't in them, say so.\n\n"
        f"DOCUMENTS:\n{corpus}"
    ),
    messages=[{"role": "user", "content": question}],
)

print(response.content[0].text)