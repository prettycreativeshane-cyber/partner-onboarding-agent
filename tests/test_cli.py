import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]

class CliTests(unittest.TestCase):
 def execute(self,path):
  return subprocess.run([sys.executable,'-B',str(ROOT/'onboarding.py'),'--input',str(path)],capture_output=True,text=True)
 def test_example_snapshot(self):
  p=self.execute(ROOT/'examples/input.json');self.assertEqual(p.returncode,1);out=json.loads(p.stdout);self.assertEqual(out,json.loads((ROOT/'examples/output.json').read_text()));self.assertFalse(out['activation_authorized'])
 def test_duplicate_json_key(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'invalid.json';p.write_text('{"duplicate":1,"duplicate":2}');r=self.execute(p);self.assertEqual(r.returncode,2);self.assertFalse(json.loads(r.stderr)['activation_authorized'])
 def test_missing_file(self):
  with tempfile.TemporaryDirectory() as d:
   r=self.execute(Path(d)/'missing.json');self.assertEqual(r.returncode,2);self.assertFalse(json.loads(r.stderr)['activation_authorized'])
