"""RunErrorEvent.error_type is populated on generic (non-guardrail) failures.

The guardrail handlers always passed error_type; the generic except-Exception
handlers emitted typeless events, which downstream same-error detection (the
rollout error-storm stop) could not use. error_type carries the AgniError slug
when the exception has one, else the Python class name -- stability per failure
class, not a taxonomy.
"""

from typing import Any, AsyncIterator, Iterator

from agni.agent import Agent
from agni.exceptions import ModelProviderError
from agni.models.base import Model
from agni.models.response import ModelResponse
from agni.run.agent import RunErrorEvent
from agni.run.base import RunStatus


class ExplodingModel(Model):
    def __init__(self, exc: BaseException) -> None:
        super().__init__(id="exploding", name="exploding", provider="test")
        self.exc = exc

    def __deepcopy__(self, memo: dict) -> "ExplodingModel":
        return type(self)(exc=self.exc)

    def invoke(self, *args: Any, **kwargs: Any) -> ModelResponse:
        raise self.exc

    async def ainvoke(self, *args: Any, **kwargs: Any) -> ModelResponse:
        raise self.exc

    def invoke_stream(self, *args: Any, **kwargs: Any) -> Iterator[ModelResponse]:
        raise self.exc
        yield  # pragma: no cover

    async def ainvoke_stream(self, *args: Any, **kwargs: Any) -> AsyncIterator[ModelResponse]:
        raise self.exc
        yield  # pragma: no cover

    def _parse_provider_response(self, response: Any, **kwargs: Any) -> ModelResponse:
        return response

    def _parse_provider_response_delta(self, response: Any) -> ModelResponse:
        return response


def test_sync_stream_error_event_carries_class_name():
    agent = Agent(model=ExplodingModel(RuntimeError("boom")), telemetry=False)
    events = list(agent.run(input="hi", stream=True, stream_events=True))
    error_events = [event for event in events if isinstance(event, RunErrorEvent)]
    assert error_events
    assert all(event.error_type == "RuntimeError" for event in error_events)


async def test_async_stream_error_event_carries_class_name():
    agent = Agent(model=ExplodingModel(RuntimeError("boom")), telemetry=False)
    events = [event async for event in agent.arun(input="hi", stream=True, stream_events=True)]
    error_events = [event for event in events if isinstance(event, RunErrorEvent)]
    assert error_events
    assert all(event.error_type == "RuntimeError" for event in error_events)


def test_non_streaming_run_still_reports_error_status():
    # Non-streaming responses do not retain events; the sweep's observable contract
    # there is unchanged (status + content), pinned so the doors stay symmetric.
    agent = Agent(model=ExplodingModel(RuntimeError("boom")), telemetry=False)
    response = agent.run(input="hi")
    assert response.status == RunStatus.error
    assert "boom" in str(response.content)


def test_error_type_of_prefers_agni_slug():
    from agni.utils.events import error_type_of

    assert error_type_of(RuntimeError("x")) == "RuntimeError"
    assert error_type_of(ModelProviderError(message="x")) == "model_provider_error"


async def test_agni_error_keeps_its_slug():
    # Typed agni exceptions keep the same snake_case slug the guardrail handlers
    # emit, so the field's vocabulary stays consistent across handler kinds.
    agent = Agent(model=ExplodingModel(ModelProviderError(message="provider down")), telemetry=False)
    events = [event async for event in agent.arun(input="hi", stream=True, stream_events=True)]
    error_events = [event for event in events if isinstance(event, RunErrorEvent)]
    assert error_events
    assert all(event.error_type == "model_provider_error" for event in error_events)
