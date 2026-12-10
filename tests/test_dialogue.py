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
    self.assertFalse(p.text.startswith('\t'))
    self.assertIn('\t\t',p.text)
    self.assertEqual(p.text.count('\t'),2)
    self.assertIsNone(p._p.find('./'+qn('w:pPr')+'/'+qn('w:ind')))
    self.assertIsNone(p.style.element.find('./'+qn('w:pPr')+'/'+qn('w:ind')))
    self.assertEqual(p.paragraph_format.space_before.pt,0)
    tabs.append([t.position.pt for t in p.style.paragraph_format.tab_stops])
   self.assertTrue(all(t==tabs[0] for t in tabs))
   self.assertEqual(tabs[0],[])
   for i,p in enumerate(doc.paragraphs):
    if p.text.startswith('지우\t\t시험') or p.text=='지우가 카메라를 내린다.':
     self.assertEqual(doc.paragraphs[i-1].text,'')
   self.assertFalse(next(r for r in ps[-1].runs if '(' in r.text).bold)
 def test_obsolete_indent_and_control_characters(self):
  import copy
  for field,value in [('indent_pt',120),('speaker','가\t나')]:
   data=copy.deepcopy(DATA);data['blocks'][2][field]=value
   with tempfile.TemporaryDirectory() as d,self.assertRaises(ValueError):b.build(data,Path(d)/'test.docx')
 def test_long_name_does_not_add_tab_positions(self):
  import copy
  data=copy.deepcopy(DATA);data['blocks'][2]['speaker']='가'*40
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'test.docx';b.build(data,out)
   doc=Document(out)
   self.assertEqual(list(doc.styles['Taxi Dialogue'].paragraph_format.tab_stops),[])
   self.assertIn('가'*40,'\n'.join(p.text for p in doc.paragraphs))

 def test_blank_paragraph_only_around_dialogue_group(self):
  cases=[DATA,{'title':'시험','include_cover':False,'blocks':[DATA['blocks'][2]]},
         {'title':'시험','include_cover':False,'blocks':[DATA['blocks'][0],DATA['blocks'][2],{'type':'page_break'},DATA['blocks'][3]]}]
  for data in cases:
   with tempfile.TemporaryDirectory() as d:
    out=Path(d)/'test.docx';b.build(data,out);ps=Document(out).paragraphs
    for i,p in enumerate(ps):
     if p.style.name=='Taxi Dialogue':
      self.assertGreater(i,0);self.assertLess(i,len(ps)-1)
      if ps[i-1].style.name!='Taxi Dialogue':self.assertEqual(ps[i-1].text,'')
      if ps[i+1].style.name!='Taxi Dialogue':self.assertEqual(ps[i+1].text,'')
      if i+2<len(ps):
       self.assertFalse(ps[i+1].text=='' and ps[i+2].style.name=='Taxi Dialogue')

 def test_single_tab_exception(self):
  import copy
  data=copy.deepcopy(DATA);data['blocks'][4]['tab_count']=1
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'test.docx';b.build(data,out)
   ps=[p for p in Document(out).paragraphs if p.style.name=='Taxi Dialogue']
   self.assertEqual([p.text.count('\t') for p in ps],[2,2,1,2])

 def test_optional_action_prefix_preserves_runs_without_extra_space(self):
  data={'title':'시험','include_cover':False,'blocks':[
   {'type':'dialogue','speaker':'민서','parts':[{'kind':'direction','text':'(한숨을 쉬며 말한다)'},{'kind':'speech','text':'안녕…'}]},
   {'type':'dialogue','speaker':'준호','text':'왔어?'}]}
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'test.docx';b.build(data,out)
   ps=[p for p in Document(out).paragraphs if p.style.name=='Taxi Dialogue']
   self.assertEqual(ps[0].text,'민서\t\t(한숨을 쉬며 말한다)안녕…')
   self.assertFalse(next(r for r in ps[0].runs if '(' in r.text).bold)
   self.assertTrue(next(r for r in ps[0].runs if '안녕' in r.text).bold)
   self.assertEqual(ps[1].text,'준호\t\t왔어?')
