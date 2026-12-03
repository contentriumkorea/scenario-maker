"""Packaging and execution checks, not claims about host model story quality."""
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('release_builder', ROOT/'tools/build_release.py')
release = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release)
STAMP = "2026-09-18 14'00"


class PortabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name)/'output'
        self.files = release.build(self.out, STAMP)

    def test_archive_has_one_matching_root_and_exact_source_bytes(self):
        with zipfile.ZipFile(self.files[0]) as archive:
            expected = release.payload()
            self.assertEqual(set(archive.namelist()), {'scenario-maker/'+n for n in expected})
            for name,data in expected.items():
                self.assertEqual(archive.read('scenario-maker/'+name),data,name)
            self.assertFalse(any(n.endswith('.pdf') or '/.git/' in n for n in archive.namelist()))

    def test_web_bundle_contains_every_reference_and_export_source(self):
        body = self.files[2].read_text(encoding='utf-8')
        for name,data in release.payload().items():
            if name.startswith('agents/') or name.endswith('.docx'):
                continue
            self.assertIn('## File: '+name,body,name)
            self.assertIn(data.decode('utf-8').replace('\r\n','\n').strip(),body,name)

    def test_checksums_match_written_artifacts(self):
        for line in self.files[-1].read_text(encoding='utf-8').splitlines():
            checksum,name = line.split('  ',1)
            self.assertEqual(hashlib.sha256((self.out/name).read_bytes()).hexdigest(),checksum)

    def test_reproducible_build(self):
        again = release.build(Path(self.temp.name)/'again',STAMP)
        self.assertEqual([p.read_bytes() for p in self.files],[p.read_bytes() for p in again])

    def test_overwrite_refused_without_changing_outputs(self):
        before = [p.read_bytes() for p in self.files]
        with self.assertRaises(FileExistsError): release.build(self.out,STAMP)
        self.assertEqual(before,[p.read_bytes() for p in self.files])

    def test_timestamp_cannot_escape_output_or_use_invalid_date(self):
        for bad in ['../escape',"2026-19-18 14'00",'2026-09-18 14:00']:
            with self.subTest(bad=bad),self.assertRaises(ValueError): release.build(self.out,bad)

    def test_core_description_fits_claude_web(self):
        text = (ROOT/'SKILL.md').read_text(encoding='utf-8')
        description = re.search(r'^description: "(.+)"$',text,re.M).group(1)
        self.assertLessEqual(len(description),200)
        self.assertLessEqual(len((ROOT/'web/assistant-instructions.md').read_text(encoding='utf-8')),2500)

    def test_local_markdown_links_exist(self):
        for path in [ROOT/'SKILL.md',ROOT/'README.md',*list((ROOT/'references').glob('*.md')),*list((ROOT/'docs').glob('*.md'))]:
            for target in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
                if '://' not in target and not target.startswith('#'):
                    self.assertTrue((path.parent/target.split('#')[0]).exists(),f'{path}: {target}')

    def test_docx_builder_runs_after_extraction_from_unrelated_cwd(self):
        extracted = Path(self.temp.name)/'extracted'
        with zipfile.ZipFile(self.files[0]) as archive: archive.extractall(extracted)
        skill = extracted/'scenario-maker'
        unrelated = Path(self.temp.name)/'unrelated'
        unrelated.mkdir()
        output = unrelated/'screenplay.docx'
        result = subprocess.run([sys.executable,'-B',str(skill/'scripts/build_screenplay_docx.py'),
                                 str(skill/'assets/screenplay-example.json'),str(output)],
                                cwd=unrelated,capture_output=True,text=True,encoding='utf-8')
        self.assertEqual(result.returncode,0,result.stderr)
        with zipfile.ZipFile(output) as doc:
            xml = doc.read('word/document.xml').decode('utf-8')
            self.assertIn('남',xml)
            self.assertIn('w:pgNumType',xml)
            self.assertNotIn('w:hanging=',xml)
            self.assertIn('<w:tab/>',xml)


if __name__ == '__main__':
    unittest.main()
