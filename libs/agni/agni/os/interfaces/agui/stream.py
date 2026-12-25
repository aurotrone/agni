from collections.abc import Iterator
from typing import Any, AsyncIterator, Dict, Optional, Union

from ag_ui.core import BaseEvent

from agni.os.interfaces.agui.handlers import is_completion_event, process_completion, process_event
from agni.os.interfaces.agui.state import StreamState
from agni.run.agent import RunCompletedEvent, RunOutputEvent
from agni.run.team import TeamRunOutputEvent


def stream_agni_response_as_agui_events(
    response_stream: Iterator[Union[RunOutputEvent, TeamRunOutputEvent]],
    thread_id: str,
    run_id: str,
    run_state: Optional[Dict[str, Any]] = None,
) -> Iterator[BaseEvent]:
    """Map the Agni response stream to AG-UI format."""
    state = StreamState(thread_id=thread_id, run_id=run_id, run_state=run_state)

    if run_state is not None:
        state.set_state_snapshot(run_state)

    terminal_chunk = None

    for chunk in response_stream:
        if is_completion_event(chunk):
            terminal_chunk = chunk
        else:
            for event in process_event(chunk, state):
                yield event

    # Process completion (or synthesize one if stream ended naturally)
    final_chunk = terminal_chunk or RunCompletedEvent()
    for event in process_completion(final_chunk, state):
        yield event


async def async_stream_agni_response_as_agui_events(
    response_stream: AsyncIterator[Union[RunOutputEvent, TeamRunOutputEvent]],
    thread_id: str,
    run_id: str,
    run_state: Optional[Dict[str, Any]] = None,
) -> AsyncIterator[BaseEvent]:
    """Map the Agni response stream to AG-UI format."""
    state = StreamState(thread_id=thread_id, run_id=run_id, run_state=run_state)

    if run_state is not None:
        state.set_state_snapshot(run_state)

    terminal_chunk = None

    async for chunk in response_stream:
        if is_completion_event(chunk):
            terminal_chunk = chunk
        else:
            for event in process_event(chunk, state):
                yield event

    # Process completion (or synthesize one if stream ended naturally)
    final_chunk = terminal_chunk or RunCompletedEvent()
    for event in process_completion(final_chunk, state):
        yield event
