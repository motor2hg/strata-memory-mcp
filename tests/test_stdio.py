"""Real SDK transport; a separate temporary synthetic vault for each run."""
import asyncio
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).absolute().parents[1]
EXPECTED = {"memory_info", "memory_stats", "list_notes", "search_notes", "read_note", "check_note", "create_note"}

class StdioTests(unittest.TestCase):
    def test_missing_vault_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = subprocess.run([sys.executable, str(ROOT/"run_memory.py"), "--vault", str(Path(tmp)/"missing")], capture_output=True, text=True, timeout=20)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(p.stdout, "")
            self.assertIn("Vault validation failed", p.stderr)

    def test_stdio_roundtrip(self):
        asyncio.run(self.roundtrip())

    async def roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).absolute()
            (root/"90-Inbox").mkdir()
            seed = root/"Seed.md"
            seed.write_text('---\nstatus: "active"\nproject: "DEMO-SEED"\nmemory_level: "core"\nversion: 1\n---\nSynthetic SEED-42', encoding="utf-8")
            before = seed.read_bytes()
            params = StdioServerParameters(command=sys.executable, args=[str(ROOT/"run_memory.py"), "--vault", str(root)], cwd=str(ROOT))
            async with asyncio.timeout(60):
                async with stdio_client(params) as (read, write):
                    async with ClientSession(read, write) as session:
                        await session.initialize()
                        tools = await session.list_tools()
                        self.assertEqual({t.name for t in tools.tools}, EXPECTED)
                        async def call(name, args=None, error=False):
                            result = await session.call_tool(name, arguments=args or {})
                            self.assertEqual(bool(result.isError), error, (name, result))
                            return "\n".join(c.text for c in result.content if c.type == "text")
                        self.assertIn("0.3.0-rc1", await call("memory_info"))
                        self.assertEqual(json.loads(await call("memory_stats"))["notes"], 1)
                        self.assertIn("Seed.md", await call("list_notes"))
                        self.assertIn("Seed.md", await call("search_notes", {"query":"SEED-42"}))
                        self.assertIn("Synthetic SEED-42", await call("read_note", {"path":"Seed.md", "max_chars":20000}))
                        args = dict(filename="New.md", content="Synthetic NOVA-72", project="DEMO-NOVA", memory_level="project", kind="test", source="synthetic")
                        self.assertIn("Exact content duplicates: 0", await call("check_note", {k:args[k] for k in ("content","project","kind")}))
                        self.assertIn("Status: draft", await call("create_note", args))
                        self.assertIn("draft", await call("read_note", {"path":"90-Inbox/New.md"}))
                        await call("create_note", args, error=True)
                        await call("read_note", {"path":"../outside.md"}, error=True)
                        self.assertEqual(json.loads(await call("memory_stats"))["notes"], 2)
            self.assertEqual(seed.read_bytes(), before)
            self.assertEqual(len(list((root/"90-Inbox").glob("*.md"))), 1)

if __name__ == "__main__": unittest.main()
