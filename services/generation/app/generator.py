import logging
import re
from typing import Optional

from groq import Groq

from .config import settings
from .prompts import SYSTEM_PROMPT, build_user_prompt

logger = logging.getLogger(__name__)


class GroqGenerator:

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
    ):

        self.api_key = api_key or settings.GROQ_API_KEY
        self.model = model or settings.GENERATION_MODEL

        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY is not set."
            )

        self.client = Groq(api_key=self.api_key)

    def generate(
        self,
        query: str,
        context: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
    ) -> dict:

        user_message = build_user_prompt(query, context)

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ]

        logger.info(f"Generating response with {self.model}")

        completion = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=temperature or settings.TEMPERATURE,
            max_tokens=max_tokens or settings.MAX_TOKENS,
            top_p=settings.TOP_P,
        )

        raw_answer = completion.choices[0].message.content or ""

        answer = self._normalize_latex(raw_answer)

        return {
            "answer": answer,
            "model": self.model,
            "usage": None,
        }

    @staticmethod
    def _normalize_latex(text: str) -> str:
        text = re.sub(r'\\\[', '$$', text)
        text = re.sub(r'\\\]', '$$', text)
        text = re.sub(r'\\\(', '$', text)
        text = re.sub(r'\\\)', '$', text)
        return text


_generator: Optional[GroqGenerator] = None


def get_generator() -> GroqGenerator:
    global _generator

    if _generator is None:
        _generator = GroqGenerator()

    return _generator