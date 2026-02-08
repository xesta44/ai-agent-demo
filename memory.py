"""
Conversation memory management.
Maintains a sliding window of recent messages with automatic summarization.
"""

from openai import OpenAI
import config


class ConversationMemory:
    """Manages conversation history with a sliding window."""

    def __init__(self, max_messages: int = None):
        self.messages = []
        self.max_messages = max_messages or config.MAX_HISTORY
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.summary = None

    def add(self, role: str, content: str):
        """Add a message to the conversation history."""
        self.messages.append({"role": role, "content": content})

        # Trim if over limit
        if len(self.messages) > self.max_messages:
            self._summarize_old()

    def _summarize_old(self):
        """Summarize older messages to save context space."""
        old = self.messages[:10]
        self.messages = self.messages[10:]

        summary_prompt = "Summarize this conversation briefly, keeping key facts:\n\n"
        for msg in old:
            summary_prompt += f"{msg['role']}: {msg['content']}\n"

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": summary_prompt}],
            max_tokens=200,
        )

        self.summary = response.choices[0].message.content

    def get_messages(self) -> list:
        """Get formatted message history for the API."""
        msgs = []

        # Add summary of older context if available
        if self.summary:
            msgs.append({
                "role": "system",
                "content": f"Previous conversation summary: {self.summary}",
            })

        msgs.extend(self.messages)
        return msgs

    def clear(self):
        """Clear all conversation history."""
        self.messages = []
        self.summary = None

    @property
    def length(self):
        return len(self.messages)
