import unittest
from power_policy import decide,GUARDS
O={**dict.fromkeys(GUARDS,False),"at":2000,"idle":True,"continuous":True,"wake_qualified":True}
class Tests(unittest.TestCase):
 def test_ready(self):self.assertFalse(decide(O,2000,100)["suspend_authorized"])
 def test_age(self):self.assertEqual(decide(O,2100,100)["status"],"HOLD_UNKNOWN")
 def test_hold(self):self.assertEqual(decide({**O,"manual_hold":True},2000,100)["status"],"HOLD_BUSY")
 def test_backup(self):self.assertEqual(decide({**O,"backup_running":True},2000,100)["status"],"HOLD_BUSY")
 def test_gap(self):self.assertEqual(decide({**O,"continuous":False},2000,100)["idle_since"],2000)
 def test_wake(self):self.assertEqual(decide({**O,"wake_qualified":False},2000,100)["status"],"HOLD_WAKE_UNQUALIFIED")
 def test_idle(self):self.assertEqual(decide(O,2000,1900)["status"],"OBSERVE_IDLE")
