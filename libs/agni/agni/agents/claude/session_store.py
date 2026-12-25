"""Claude SDK transcript storage bound to an Agni project."""

import asyncio
from typing import Any, Dict, List, Optional, Union

from agni.db.base import AsyncBaseDb, BaseDb


class AgniSessionStore:
    """Implement the SDK's async store protocol using a sync or async Agni DB.

    All incoming SDK keys use this store's project_key, including keys derived
    from the SDK working directory during resume.
    """

    framework = "claude-agent-sdk"

    def __init__(self, db: Union[BaseDb, AsyncBaseDb], project_key: str, agni_session_id: str):
        self.db = db
        self.project_key = project_key
        self.agni_session_id = agni_session_id

    async def _call(self, method: str, **kwargs: Any) -> Any:
        fn = getattr(self.db, method)
        if isinstance(self.db, AsyncBaseDb):
            return await fn(framework=self.framework, project_key=self.project_key, **kwargs)
        return await asyncio.to_thread(fn, framework=self.framework, project_key=self.project_key, **kwargs)

    async def append(self, key: Dict[str, Any], entries: List[Dict[str, Any]]) -> None:
        await self._call(
            "append_transcript_entries",
            session_id=key["session_id"],
            subpath=key.get("subpath"),
            entries=entries,
            agni_session_id=self.agni_session_id,
        )

    async def load(self, key: Dict[str, Any]) -> Optional[List[Dict[str, Any]]]:
        entries = await self._call("get_transcript_entries", session_id=key["session_id"], subpath=key.get("subpath"))
        return entries or None

    async def list_sessions(self, project_key: str) -> List[Dict[str, Any]]:
        return await self._call("list_transcript_sessions")

    async def list_subkeys(self, key: Dict[str, Any]) -> List[str]:
        return await self._call("list_transcript_subpaths", session_id=key["session_id"])

    async def delete(self, key: Dict[str, Any]) -> None:
        await self._call("delete_transcript", session_id=key["session_id"], subpath=key.get("subpath"))
