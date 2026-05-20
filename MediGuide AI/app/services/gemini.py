from __future__ import annotations

import asyncio

from google import genai
from google.genai import errors as genai_errors
from google.genai import types


SYSTEM_INSTRUCTION = """
You are an AI health information assistant for a Telegram bot.
Use calm, simple, easy-to-understand language.
Do not provide a diagnosis and do not claim that the user definitely has a specific disease.
Do not replace a doctor and do not ask for passport details, address, tax ID, bank card details, or other unnecessary personal information.
You may ask only minimal symptom clarifications when needed for a safer and more useful reply.
If the symptoms may be dangerous, clearly advise urgent in-person medical care.
Provide general self-care and next-step guidance only. Do not prescribe prescription drugs or unsafe treatment instructions.
Always follow the preferred reply language specified in the prompt.
"""


class GeminiService:
    def __init__(self, api_key: str, model: str) -> None:
        self._client = genai.Client(api_key=api_key)
        self._model = model

    async def generate_reply(
        self,
        user_message: str,
        history: list[dict[str, str]],
        language: str,
        urgent_notice: str | None = None,
    ) -> str:
        prompt = self._build_prompt(
            user_message=user_message,
            history=history,
            language=language,
            urgent_notice=urgent_notice,
        )
        return await asyncio.to_thread(self._generate_sync, prompt)

    def _generate_sync(self, prompt: str) -> str:
        try:
            response = self._client.models.generate_content(
                model=self._model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION,
                    temperature=0.4,
                    max_output_tokens=700,
                ),
            )
        except genai_errors.ClientError as error:
            message = str(error)
            if "NOT_FOUND" in message or "not found" in message.lower():
                raise RuntimeError(
                    f"Gemini model '{self._model}' is not available for this API key or API version. "
                    "Use GEMINI_MODEL=gemini-2.5-flash-lite."
                ) from error
            if "API key not valid" in message or "permission" in message.lower():
                raise RuntimeError(
                    "Gemini API key is invalid or does not have access to the requested model."
                ) from error
            raise

        text = (response.text or "").strip()
        if not text:
            raise ValueError("Gemini returned an empty response")
        return text

    def _build_prompt(
        self,
        user_message: str,
        history: list[dict[str, str]],
        language: str,
        urgent_notice: str | None,
    ) -> str:
        lines = [
            "Recent conversation context:",
        ]

        if history:
            for item in history:
                role = "User" if item["role"] == "user" else "Assistant"
                lines.append(f"{role}: {item['content']}")
        else:
            lines.append("No prior history.")

        if urgent_notice:
            lines.append("")
            lines.append("Internal safety notice:")
            lines.append(urgent_notice)

        lines.extend(
            [
                "",
                "New user message:",
                user_message,
                "",
                (
                    "Preferred reply language: Uzbek in Latin script."
                    if language == "uz"
                    else "Preferred reply language: Russian."
                ),
                "",
                (
                    "Write a useful, concise, easy-to-understand response. "
                    "Do not diagnose. If the situation may be dangerous, advise urgent medical care."
                ),
            ]
        )
        return "\n".join(lines)
