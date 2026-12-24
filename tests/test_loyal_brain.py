import asyncio
import tempfile
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, patch

import llm


ROOT = Path(__file__).resolve().parents[1]


class _FakeResponse:
    def raise_for_status(self):
        return None

    def json(self):
        return {"choices": [{"message": {"content": "Hello there friend"}}]}


class _FakeClient:
    calls = []

    def __init__(self, *args, **kwargs):
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False

    async def post(self, url, headers, json):
        self.calls.append((url, headers, json))
        return _FakeResponse()


class LoyalBrainTest(unittest.TestCase):
    def test_loyal_uses_authenticated_loopback_patched_server(self):
        with (
            patch.object(llm, "_LOYAL_HOME", "/opt/loyal"),
            patch.object(llm, "_LOYAL_MODEL", "/opt/loyal/loyal-6gb.gguf"),
            patch.object(llm, "_LOYAL_PORT", 8080),
        ):
            command = llm._loyal_server_command("test-key")
        self.assertEqual(command[command.index("--host") + 1], "127.0.0.1")
        self.assertEqual(command[command.index("--api-key") + 1], "test-key")
        self.assertEqual(command[command.index("--fit") + 1], "off")
        self.assertIn("--no-webui", command)
        self.assertNotIn("loyal-6gb", [name for name, _ in llm._GGUF_POOL])

    def test_loyal_local_calls_chat_completions_with_auth(self):
        _FakeClient.calls = []
        with tempfile.TemporaryDirectory() as tmp:
            server = Path(tmp) / "llama-server"
            server.write_text("", encoding="utf-8")
            server.chmod(0o755)
            model = Path(tmp) / "loyal-6gb.gguf"
            model.write_bytes(b"test")
            with (
                patch.object(llm, "_LOYAL_HOME", tmp),
                patch.object(llm, "_LOYAL_MODEL", str(model)),
                patch.object(llm, "_loyal_ready", new=AsyncMock(return_value=True)),
                patch.object(llm, "_LOYAL_API_KEY", "test-key"),
                patch.object(llm.httpx, "AsyncClient", _FakeClient),
                patch.object(llm, "_BRAIN_COOLDOWN", {}),
                patch.object(llm, "_save_cooldowns", lambda: None),
            ):
                text = asyncio.run(llm._loyal_local(
                    [{"role": "user", "content": "Say hello"}],
                    0.2,
                    20,
                    force=True,
                ))
        self.assertEqual(text, "Hello there friend")
        url, headers, payload = _FakeClient.calls[0]
        self.assertTrue(url.endswith("/v1/chat/completions"))
        self.assertEqual(headers["Authorization"], "Bearer test-key")
        self.assertEqual(payload["model"], "loyal")
        self.assertEqual(payload["chat_template_kwargs"], {"enable_thinking": False})

    def test_bot_workflow_pins_loyal_runtime_and_model(self):
        text = (ROOT / ".github" / "workflows" / "bot.yml").read_text(encoding="utf-8")
        self.assertIn("~/.cache/loyal-llama", text)
        self.assertIn("holazt/loyal-llama/releases/download/loyal-6gb-1f1e6cb26-20261217", text)
        self.assertIn("d3bf21cbab0f3dcaeab26d9ca872a9ae3132228619e5df722e756f047cf117d9", text)
        self.assertIn("fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079", text)


if __name__ == "__main__":
    unittest.main()
