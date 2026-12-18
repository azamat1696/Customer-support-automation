"""Turn settings into a Pydantic AI model id: ``provider:model``.

``LLM_PROVIDER`` is the default provider. ``CLASSIFIER_MODEL`` and
``AGENT_MODEL`` are model ids. A value that already contains ``:`` is a
full id and keeps its own provider, so one role can differ from the rest.
"""

from app.config import settings


def resolve_model(model: str, *, provider: str | None = None) -> str:
    model = model.strip()
    if not model:
        raise ValueError("Model name is empty. Set CLASSIFIER_MODEL or AGENT_MODEL.")
    if ":" in model:
        return model
    chosen = (provider if provider is not None else settings.llm_provider).strip()
    if not chosen:
        raise ValueError(
            f"Model {model!r} has no provider. "
            f"Set LLM_PROVIDER or use a full id like 'groq:{model}'."
        )
    return f"{chosen}:{model}"
