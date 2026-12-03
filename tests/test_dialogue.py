import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('screenplay',ROOT/'scripts/build_screenplay_docx.py')
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
DATA={'title':'대사 편집 검증','include_cover':False,'blocks':[
 {'type':'scene','number':1,'location':'축제 입구','time':'저녁'},
 {'type':'action','text':'지우가 카메라를 들고 입구에 선다.'},
 {'type':'dialogue','speaker':'지우','text':'시험 끝! 저녁 먹으러 구미 라면축제에 왔어요.'},
 {'type':'dialogue','speaker':'성호','text':'넌 또 뭘 그렇게 찍어?'},
 {'type':'dialogue','speaker':'라면축제 현장 안내방송','text':'잠시 안내 말씀 드립니다. 줄을 따라 천천히 이동해 주세요. ' * 12},
 {'type':'action','text':'지우가 카메라를 내린다.'},
 {'type':'dialogue','speaker':'지우','parts':[{'kind':'direction','text':'(웃으며) '},{'kind':'speech','text':'여기부터 찍자.'}]},
 {'type':'end'}]}
class DialogueTests(unittest.TestCase):
 def test_editable_tabs_paragraphs_and_blanks(self):
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'test.docx';b.build(DATA,out);doc=Document(out)
   ps=[p for p in doc.paragraphs if p.style.name=='Taxi Dialogue']
   self.assertEqual(len(ps),4)
   tabs=[]
   for p in ps:
    self.assertTrue(p.text.startswith('\t'))
    self.assertEqual(p.text.count('\t'),2)
    self.assertIsNone(p._p.find('./'+qn('w:pPr')+'/'+qn('w:ind')))
    self.assertIsNone(p.style.element.find('./'+qn('w:pPr')+'/'+qn('w:ind')))
    self.assertEqual(p.paragraph_format.space_before.pt,0)
    tabs.append([t.position.pt for t in p.style.paragraph_format.tab_stops])
   self.assertTrue(all(t==tabs[0] for t in tabs))
   self.assertGreater(tabs[0][1],100)
   for i,p in enumerate(doc.paragraphs):
    if p.text.startswith('\t지우\t시험') or p.text=='지우가 카메라를 내린다.':
     self.assertEqual(doc.paragraphs[i-1].text,'')
   self.assertFalse(next(r for r in ps[-1].runs if '(' in r.text).bold)
 def test_obsolete_indent_and_overwide_label(self):
  import copy
  for field,value in [('indent_pt',120),('speaker','가'*60),('speaker','가\t나')]:
   data=copy.deepcopy(DATA);data['blocks'][2][field]=value
   with tempfile.TemporaryDirectory() as d,self.assertRaises(ValueError):b.build(data,Path(d)/'test.docx')
 def test_profile_tabs(self):
  with tempfile.TemporaryDirectory() as d:
   cfg=json.loads(b.PROFILE.read_text(encoding='utf-8'));cfg['document']['dialogue_name_tab_pt']=30;cfg['document']['dialogue_speech_tab_pt']=220
   profile=Path(d)/'profile.json';profile.write_text(json.dumps(cfg),encoding='utf-8')
   out=Path(d)/'test.docx';b.build(DATA,out,profile)
   self.assertEqual([t.position.pt for t in Document(out).styles['Taxi Dialogue'].paragraph_format.tab_stops],[30,220])
