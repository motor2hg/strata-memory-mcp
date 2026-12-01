import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).absolute().parents[1]
sys.path.insert(0, str(ROOT))
import memory_mcp as base
import memory_mcp_v030_rc1 as rc

def fixture(root, rel, body, status="active", project="DEMO-ATLAS", version=1):
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    meta = dict(status=status, project=project, memory_level="project", type="design", version=version)
    front = "\n".join(f"{k}: {json.dumps(v)}" for k, v in meta.items())
    p.write_text(f"---\n{front}\n---\n\n{body}\n", encoding="utf-8")
    return p

class DirectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).absolute()
        (self.root / base.INBOX).mkdir()
        self.patcher = patch.object(base, "ROOT", self.root)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)
        self.current = fixture(self.root, "10-Projects/Adapter.md", "ATLAS-42 переходника диаметр 73 мм")
        self.old = fixture(self.root, "80-History/Old.md", "ATLAS-42 прежний диаметр 70 мм", status="superseded")
        self.draft = fixture(self.root, "90-Inbox/Draft.md", "BOREAL-73 synthetic draft", status="draft", project="DEMO-BOREAL")

    def create(self, **overrides):
        args = dict(filename="New.md", content="Synthetic new content LUMEN-9", project="DEMO-LUMEN", memory_level="project", kind="test", source="synthetic fixture")
        args.update(overrides)
        return rc.create_note(**args)

    def test_original_hashes(self):
        expected = {"memory_mcp.py": "380749735c5eba04c56b9d9eff99aed5fd93c1e79879a0d4b2cdcaa94a0b0599", "memory_mcp_v030_rc1.py": "aca07f65dbfd4fe3946fc4006505812241c2fb1d187b59ee0ec3ab02cd690a2b"}
        for name, digest in expected.items():
            self.assertEqual(hashlib.sha256((ROOT/name).read_bytes()).hexdigest(), digest)

    def test_info_stats(self):
        self.assertIn("0.3.0-rc1", rc.memory_info())
        s = json.loads(rc.memory_stats())
        self.assertEqual(s["notes"], 3)
        self.assertEqual(s["by_status"], {"active":1,"superseded":1,"draft":1})

    def test_list_history(self):
        self.assertIn("Total: 2", rc.list_notes())
        self.assertNotIn("Old.md", rc.list_notes())
        self.assertIn("Total: 3", rc.list_notes(include_history=True))
        self.assertNotIn("Adapter.md", rc.list_notes(limit=1, offset=1))

    def test_search_and_history(self):
        self.assertIn("Matches: 1", rc.search_notes("ATLAS-42 диаметр"))
        self.assertIn("Matches: 2", rc.search_notes("ATLAS-42 диаметр", include_history=True))
        self.assertEqual(rc.search_notes("ATLAS-42 unknown-token"), "Matches: 0")
        self.assertEqual(rc.search_notes("ATLAS-4"), "Matches: 0")
        self.assertEqual(rc.search_notes("please show me"), "Matches: 0")

    def test_russian_heuristic(self):
        self.assertIn("Adapter.md", rc.search_notes("переходник"))

    def test_pagination(self):
        rel = "10-Projects/Adapter.md"
        first = rc.read_note(rel, max_chars=5)
        self.assertIn("Next offset: 5", first)
        self.assertTrue(first.endswith(self.current.read_bytes().decode("utf-8-sig")[:5]))
        self.assertIn("Next offset: none (EOF)", rc.read_note(rel, offset=100000))
        self.assertIn("status=superseded", rc.read_note("80-History/Old.md"))

    def test_clamp_and_invalid_inputs(self):
        p = self.root / "Long.md"
        p.write_text("a"*13000, encoding="utf-8")
        self.assertIn("Next offset: 12000", rc.read_note("Long.md", max_chars=20000))
        for action in (lambda:rc.read_note("Long.md", offset=-1), lambda:rc.read_note("Long.md", max_chars=0), lambda:rc.list_notes(limit=101), lambda:rc.search_notes("x", limit=21)):
            with self.assertRaises(ValueError): action()

    def test_create_draft_and_no_mutation(self):
        before = self.current.read_bytes()
        self.assertIn("Status: draft", self.create())
        p = self.root / "90-Inbox/New.md"
        meta, body = rc.split_note(p.read_text(encoding="utf-8"))
        self.assertEqual(meta["status"], "draft")
        self.assertEqual(meta["version"], 1)
        self.assertIn("LUMEN-9", body)
        self.assertEqual(before, self.current.read_bytes())

    def test_duplicate_and_related(self):
        content = "ATLAS-42 переходника диаметр 73 мм"
        self.assertIn("Exact content duplicates: 1", rc.check_note(content, "DEMO-ATLAS", "design"))
        with self.assertRaisesRegex(ValueError, "Exact duplicate"):
            self.create(content=content, project="DEMO-ATLAS", kind="design", allow_related=True)
        with self.assertRaisesRegex(ValueError, "Related notes"):
            self.create(project="DEMO-ATLAS", kind="design")
        self.assertFalse((self.root/"90-Inbox/New.md").exists())

    def test_supersedes_reference(self):
        before = self.current.read_bytes()
        self.create(project="DEMO-ATLAS", kind="design", supersedes=["10-Projects/Adapter.md"], allow_related=True)
        meta, _ = rc.split_note((self.root/"90-Inbox/New.md").read_text(encoding="utf-8"))
        self.assertEqual(meta["version"], 2)
        self.assertEqual(meta["supersedes"], ["10-Projects/Adapter.md"])
        self.assertEqual(before, self.current.read_bytes())
        with self.assertRaisesRegex(ValueError, "same project"):
            self.create(filename="Other.md", supersedes=["10-Projects/Adapter.md"], allow_related=True)

    def test_no_overwrite(self):
        self.create()
        p = self.root/"90-Inbox/New.md"
        before = p.read_bytes()
        with self.assertRaises(FileExistsError):
            self.create(content="Another fictional body", project="DEMO-OTHER")
        self.assertEqual(before, p.read_bytes())

    def test_path_and_size_rules(self):
        for rel in ("../outside.md", "/outside.md", "10-Projects/../Adapter.md", "C:/outside.md", "foo.txt", "10-Projects\\Adapter.md"):
            with self.assertRaises(ValueError): rc.read_note(rel)
        for name in ("../x.md", "CON.md", "AUX.md", "bad.txt"):
            with self.assertRaises(ValueError): self.create(filename=name)
        with self.assertRaises(ValueError): self.create(content="x"*65536)
        with self.assertRaises(ValueError): self.create(content="---\nstatus: active")
        (self.root/"Large.md").write_bytes(b"x"*65537)
        with self.assertRaises(ValueError): rc.read_note("Large.md")
        self.assertEqual(json.loads(rc.memory_stats())["unreadable"], 1)

    def test_ambiguous_metadata(self):
        meta, _ = rc.split_note("---\nstatus: draft\nstatus: active\n---\nBody")
        self.assertEqual(rc.status_of(meta), "unclassified")

    def test_symlink_rejected_when_supported(self):
        link = self.root/"Link.md"
        try: link.symlink_to(self.current)
        except (OSError, NotImplementedError) as exc: self.skipTest(f"symlink unavailable: {type(exc).__name__}")
        with self.assertRaises(ValueError): rc.read_note("Link.md")

if __name__ == "__main__": unittest.main()
