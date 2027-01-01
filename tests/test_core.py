import unittest
from onboarding import evaluate

def milestone(**kw):return dict(milestone_id='scope',description='Review scope',owner='operator-a',requires=[],required_permissions=['read-brief'],status='complete',evidence_ref='synthetic-proof')|kw

def permission(**kw):return dict(permission_id='read-brief',state='approved',scope='Read fictional brief',evidence_ref='synthetic-approval')|kw
class Tests(unittest.TestCase):
 def run_case(self,ms=None,ps=None):return evaluate({'partner_id':'fictional-partner','milestones':[milestone()] if ms is None else ms,'permissions':[permission()] if ps is None else ps})
 def test_verified(self):self.assertEqual(self.run_case()['milestones'][0]['state'],'evidenced_complete')
 def test_unknown_approval(self):self.assertEqual(self.run_case(ps=[])['milestones'][0]['state'],'blocked')
 def test_permission_denied(self):self.assertEqual(self.run_case(ps=[permission(state='denied')])['milestones'][0]['state'],'blocked')
 def test_permission_missing_proof(self):self.assertEqual(self.run_case(ps=[permission(evidence_ref='')])['milestones'][0]['state'],'blocked')
 def test_complete_without_proof(self):self.assertEqual(self.run_case([milestone(evidence_ref='')])['milestones'][0]['state'],'unverified')
 def test_pending(self):self.assertEqual(self.run_case([milestone(status='pending')])['milestones'][0]['state'],'ready_for_review')
 def test_dependency(self):self.assertEqual(self.run_case([milestone(status='pending'),milestone(milestone_id='launch',requires=['scope'])])['milestones'][1]['state'],'blocked')
 def test_unknown_dependency(self):self.assertEqual(self.run_case([milestone(requires=['unknown'])])['milestones'][0]['state'],'blocked')
 def test_cycle(self):
  with self.assertRaises(ValueError):self.run_case([milestone(requires=['scope'])])
 def test_duplicate_milestone(self):
  with self.assertRaises(ValueError):self.run_case([milestone(),milestone()])
 def test_duplicate_permission(self):
  with self.assertRaises(ValueError):self.run_case(ps=[permission(),permission()])
 def test_no_activation(self):self.assertFalse(self.run_case()['activation_authorized'])
 def test_hold(self):self.assertEqual(self.run_case([milestone(status='held')])['milestones'][0]['state'],'blocked')
 def test_unknown_state(self):
  with self.assertRaises(ValueError):self.run_case([milestone(status='live')])
 def test_dependency_reverse_order(self):self.assertEqual(self.run_case([milestone(milestone_id='next',requires=['scope']),milestone()])['milestones'][0]['state'],'evidenced_complete')
