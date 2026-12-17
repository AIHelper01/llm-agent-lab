"""Shared chat settings for the Chinese and English agent labs."""
import os
from pathlib import Path

from dotenv import dotenv_values

ENV_FILE = Path(__file__).with_name(".env")
PREFIXES = {"qwen": "vLLM_QWEN", "deepseek": "DEEPSEEK"}


def chat_config(provider=None):
    """Read the project file on each call. Never switch providers on error."""
    values = {**os.environ, **dotenv_values(ENV_FILE)}
    name = (provider or values.get("AGENT_PROVIDER") or "qwen").strip().lower()
    if name not in PREFIXES:
        raise ValueError("AGENT_PROVIDER must be qwen or deepseek")
    prefix = PREFIXES[name]

    def required(field):
        key = f"{prefix}_{field}"
        value = values.get(key)
        if not value or not value.strip():
            raise ValueError(f"Set {key} in the project .env")
        return value.strip()

    return dict(model=required("MODEL_ID"), base_url=required("BASE_URL"),
                api_key=required("API_KEY"))


def chat_client(provider=None):
    """Return an OpenAI-compatible client, the model ID and request options."""
    from openai import OpenAI

    config = chat_config(provider)
    model = config.pop("model")
    options = request_options(model)
    return OpenAI(**config), model, options


def request_options(model):
    # Keep the tool-call history portable across both providers.
    if model == "deepseek-flash":
        return {"extra_body": {"thinking": {"type": "disabled"}}}
    return {}


def create_model(provider=None, temperature=0.1, max_tokens=3000):
    """Build a LangChain chat model using the same route as the OpenAI SDK."""
    from langchain.chat_models import init_chat_model

    config = chat_config(provider)
    return init_chat_model(model_provider="openai", **config,
                           temperature=temperature, max_tokens=max_tokens,
                           **request_options(config["model"]))
