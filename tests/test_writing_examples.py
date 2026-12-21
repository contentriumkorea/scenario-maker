"""Check the examples that writing agents actually read, including the shipped DOCX."""
import json
import re
import tempfile
import unittest
from pathlib import Path

from docx import Document

from scripts.build_screenplay_docx import build

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "references"


class WritingExamples(unittest.TestCase):
    def test_dialogue_in_lessons_and_readme(self):
        for name in ("story-development", "screenplay-cases", "craft-lab", "output-forms", "README"):
            path = ROOT / "README.md" if name == "README" else REFS / (name + ".md")
            samples = re.findall(r"```text\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)
            turns = 0
            for sample in samples:
                lines = sample.splitlines()
                for i, line in enumerate(lines):
                    with self.subTest(example=name, line=line):
                        self.assertNotRegex(line, r"^[가-힣]+(?: \([A-Z.]+\))? {3,}\S")
                        if "\t" not in line:
                            continue
                        turns += 1
                        speaker, speech = re.split(r"\t+", line)
                        self.assertIn(line.count("\t"), (1, 2))
                        self.assertTrue(speaker and speech)
                        self.assertEqual(speaker.strip(), speaker)
                        self.assertEqual(speech.strip(), speech)
                        self.assertNotRegex(speech, r"^\([^)]*\)\s+")
                        if i > 1 and not lines[i - 1]:
                            self.assertNotIn("\t", lines[i - 2], "blank inside dialogue")
                        for neighbor in lines[max(0, i-1):i] + lines[i+1:i+2]:
                            self.assertTrue(not neighbor or "\t" in neighbor, "missing gap at group boundary")
            self.assertGreater(turns, 0, name)

    def test_template_agrees_with_script(self):
        data = json.loads((ROOT / "assets/screenplay-example.json").read_text(encoding="utf-8"))
        paragraphs = Document(ROOT / "assets/screenplay-template.docx").paragraphs
        expected = []
        for block in data["blocks"]:
            if block["type"] != "dialogue":
                continue
            parts = block.get("parts", [block])
            if parts[0].get("kind") == "direction":
                self.assertEqual(parts[0]["text"], parts[0]["text"].rstrip())
            expected.append(block["speaker"] + "\t" * block.get("tab_count", 2)
                            + "".join(part["text"] for part in parts))
        spoken = [p for p in paragraphs if p.style.name == "Taxi Dialogue"]
        self.assertEqual([p.text for p in spoken], expected)
        self.assertEqual({p.text.count("\t") for p in spoken}, {1, 2})
        for p in spoken:
            self.assertEqual(len(p.paragraph_format.tab_stops), 0)
            in_speech = False
            direction = False
            for run in p.runs:
                if "\t" in run.text:
                    in_speech = True
                    continue
                if not run.text.strip():
                    continue
                if in_speech and run.text.startswith("("):
                    direction = True
                self.assertEqual(run.bold, not direction, run.text)
                if direction and run.text.rstrip().endswith(")"):
                    direction = False

    def test_end_attaches_to_action_or_last_speech_unless_page_break(self):
        for last in ({"type": "action", "text": "문이 닫힌다."},
                     {"type": "dialogue", "speaker": "미나", "text": "먼저 가."}):
            for explicit in (False, True):
                with self.subTest(last=last["type"], explicit=explicit), tempfile.TemporaryDirectory() as tmp:
                    blocks = [last] + ([{"type": "page_break"}] if explicit else []) + [{"type": "end"}]
                    path = Path(tmp) / "last.docx"
                    build({"title": "시험", "include_cover": False, "blocks": blocks}, path)
                    ps = Document(path).paragraphs
                    self.assertEqual(ps[-1].text, "-END-")
                    prior = next(i for i, p in enumerate(ps) if last["text"] in p.text)
                    if explicit:
                        self.assertFalse(ps[prior].paragraph_format.keep_with_next)
                    else:
                        self.assertTrue(all(p.paragraph_format.keep_with_next for p in ps[prior:-1]))
                        if last["type"] == "dialogue":
                            self.assertEqual([p.text for p in ps[prior+1:-1]], [""])

    def test_timed_lessons_have_no_gaps(self):
        for name, target in (("short-film", 420), ("promotional", 60), ("short-form", 45)):
            with self.subTest(lesson=name):
                body = (REFS / (name + ".md")).read_text(encoding="utf-8")
                times = re.findall(r"^\| (\d\d):(\d\d)–(\d\d):(\d\d) \|", body, re.M)
                previous = 0
                for row in times:
                    a, b, c, d = map(int, row)
                    self.assertLess(max(b, d), 60)
                    self.assertEqual(60 * a + b, previous)
                    self.assertGreater(60 * c + d, previous)
                    previous = 60 * c + d
                self.assertEqual(previous, target)
