import importlib.util,unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location('calc',Path(__file__).parents[1]/'tools/calculate.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
R={'currency':'USD','unit':'per_million_tokens','observed_at':'2026-10-12','group':'test','kind':'synthetic-test','models':{'test':{'uncached_input':'2','output':'10','cache_read':'0.2','cache_write':None}}}
def row(**kw):return {'request_id':'1','model':'test','status':'success','uncached_input':'10000','output':'2000','cache_read':'0','cache_write':'0',**kw}
class CostTests(unittest.TestCase):
    def test_exact_decimal_and_actual_difference(self):
        r=c.calculate([row(actual_usd='0.041')],R);self.assertEqual(r['estimated_usd'],'0.04');self.assertEqual(r['requests'][0]['difference_usd'],'0.001')
    def test_cache_and_failed_attempts(self):
        r=c.calculate([row(uncached_input='1000',output='0',cache_read='9000',status='failed')],R);self.assertEqual(r['estimated_usd'],'0.0038');self.assertIsNone(r['actual_usd'])
    def test_missing_rate_duplicate_negative_nan_rejected(self):
        for rows in [[row(cache_write='1')],[row(),row()],[row(output='-1')],[row(output='NaN')],[row(output='1.5')]]:
            with self.assertRaises(ValueError):c.calculate(rows,R)
if __name__=='__main__':unittest.main()
