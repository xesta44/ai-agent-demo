"""
Main AI Agent — combines RAG, memory, and tools into a conversational assistant.
"""

from openai import OpenAI
from rag import KnowledgeBase
from memory import ConversationMemory
from tools import get_tools_description
import config


class Agent:
    """Custom AI agent with RAG, memory, and tool support."""

    def __init__(self):
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.knowledge_base = KnowledgeBase()
        self.memory = ConversationMemory()

        # Try loading existing knowledge base
        if not self.knowledge_base.load_existing():
            self.knowledge_base.load_documents()

    def respond(self, user_input: str, use_rag: bool = True) -> str:
        """Generate a response to user input."""

        # Search knowledge base for relevant context
        context = ""
        sources = []
        if use_rag and self.knowledge_base.vectorstore:
            results = self.knowledge_base.search(user_input)
            if results:
                context = self.knowledge_base.format_context(results)
                sources = [r["source"] for r in results]

        # Build system prompt
        system_prompt = config.SYSTEM_PROMPT
        system_prompt += f"\n\n{get_tools_description()}"

        if context:
            system_prompt += f"\n\nRelevant knowledge base context:\n{context}"

        # Build messages
        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(self.memory.get_messages())
        messages.append({"role": "user", "content": user_input})

        # Generate response
        response = self.client.chat.completions.create(
            model=config.MODEL_NAME,
            messages=messages,
            max_tokens=1000,
            temperature=0.7,
        )

        reply = response.choices[0].message.content

        # Update memory
        self.memory.add("user", user_input)
        self.memory.add("assistant", reply)

        return reply, sources

    def ingest_documents(self, directory: str = None):
        """Load new documents into the knowledge base."""
        self.knowledge_base.load_documents(directory)

    def clear_memory(self):
        """Reset conversation memory."""
        self.memory.clear()
