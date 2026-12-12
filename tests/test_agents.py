import unittest,pandas as pd
from src.agents import DataProfiler,Analyst
class AgentTests(unittest.TestCase):
 def setUp(self): self.df=pd.DataFrame({"region":["N","S","N"],"sales":[10,20,30]})
 def test_profile_counts(self): self.assertEqual(DataProfiler().run(self.df)["rows"],3)
 def test_analyst_group_summary(self): self.assertTrue(Analyst().run(self.df,"sales by region")["group_summary"])
if __name__=="__main__": unittest.main()
