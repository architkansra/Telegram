import asyncio
import unittest
from unittest.mock import AsyncMock, patch

import llm


class BrainChainTest(unittest.TestCase):
    def test_online_chain_covers_every_online_brain(self):
        expected = (set(llm._BRAIN_CALLS) - {
            "ollama_local", "llama_cpp", "hf_local", "onnx_local", "loyal_6gb",
        }) | {"nim", "gemini", "groq"}
        self.assertEqual(set(llm._ONLINE_CHAIN), expected)
        self.assertEqual(len(llm._ONLINE_CHAIN), len(expected))
        self.assertEqual(
            llm._ONLINE_CHAIN[:5],
            ("modelscope_kimi", "openrouter", "nim", "blockrun", "sambanova"),
        )

    def test_offline_chain_and_pools_are_smartest_first(self):
        self.assertEqual(llm._OFFLINE_CHAIN[0], "loyal_6gb")
        self.assertIs(llm._BRAIN_CALLS["loyal_6gb"], llm._loyal_local)
        self.assertEqual(llm._OLLAMA_LADDER[0], "dolphin-mistral:7b")
        self.assertEqual(llm._GGUF_POOL[0][0], "llama3.2-3b")
        self.assertEqual(llm._HF_POOL[0], "microsoft/Phi-3-mini-4k-instruct")
        self.assertEqual(llm._PREWARM_TOP[0], "dolphin-mistral:7b")

    def test_brain_uses_online_chain_order(self):
        first = AsyncMock(return_value="")
        second = AsyncMock(return_value="second brain")
        with (
            patch.object(llm, "_ONLINE_CHAIN", ("first", "second")),
            patch.dict(llm._BRAIN_CALLS, {"first": first, "second": second}),
            patch.object(llm, "_cooldown_ok", return_value=True),
            patch.object(llm, "_budget_left", return_value=True),
            patch.object(llm, "_record_call"),
            patch("skill_loader.append", return_value="system"),
        ):
            result = asyncio.run(llm.brain("test"))
        self.assertEqual(result, "second brain")
        first.assert_awaited_once()
        second.assert_awaited_once()

    def test_brain_uses_offline_chain_after_online_fail(self):
        online = AsyncMock(return_value="")
        loyal = AsyncMock(return_value="loyal text")
        ollama = AsyncMock(return_value="ollama text")
        with (
            patch.object(llm, "_ONLINE_CHAIN", ("online",)),
            patch.object(llm, "_OFFLINE_CHAIN", ("loyal_6gb", "ollama_local")),
            patch.object(llm, "_RESERVE_BRAINS", ()),
            patch.object(llm, "_RESERVE_BANK_2", ()),
            patch.dict(llm._BRAIN_CALLS, {
                "online": online,
                "loyal_6gb": loyal,
                "ollama_local": ollama,
            }),
            patch.object(llm, "_cooldown_ok", return_value=True),
            patch.object(llm, "_budget_left", return_value=True),
            patch.object(llm, "_record_call"),
            patch.object(llm, "_spawn_prewarm"),
            patch("skill_loader.append", return_value="system"),
            patch("errorbox.record_event"),
        ):
            result = asyncio.run(llm.brain("test"))
        self.assertEqual(result, "loyal text")
        loyal.assert_awaited_once()
        ollama.assert_not_awaited()

    def test_reserve_skips_cooldown_but_preserves_force_fallback(self):
        pollinations = AsyncMock(return_value="should-not-run")
        kilo = AsyncMock(return_value="reserve text")
        with (
            patch.object(llm, "_ONLINE_CHAIN", ()),
            patch.object(llm, "_RESERVE_BRAINS", ("pollinations", "kilo")),
            patch.object(llm, "_RESERVE_BANK_2", ()),
            patch.object(llm, "_OFFLINE_CHAIN", ()),
            patch.dict(llm._BRAIN_CALLS, {"pollinations": pollinations}),
            patch.object(llm, "_kilo", new=kilo),
            patch.object(llm, "_cooldown_ok", side_effect=lambda name: name != "pollinations"),
            patch.object(llm, "_budget_left", return_value=True),
            patch.object(llm, "_record_call"),
            patch.object(llm, "_spawn_prewarm"),
            patch("skill_loader.append", return_value="system"),
            patch("errorbox.record_event"),
        ):
            result = asyncio.run(llm.brain("test"))
        self.assertEqual(result, "reserve text")
        pollinations.assert_not_awaited()
        kilo.assert_awaited_once()
        self.assertTrue(kilo.await_args.kwargs["force"])

    def test_groq_big_uses_big_model(self):
        with (
            patch.object(llm, "_groq", new=AsyncMock(return_value="text")) as groq,
            patch.object(llm, "_record_call"),
            patch.object(llm, "_cooldown_ok", return_value=True),
        ):
            result = asyncio.run(llm._call_brain_named(
                "groq", [], "prompt", "system", 0.8, 10, big=True, mark_fail=False,
            ))
        self.assertEqual(result, "text")
        groq.assert_awaited_once_with(llm.BRAIN_BIG, [], 0.8, 10)


if __name__ == "__main__":
    unittest.main()
