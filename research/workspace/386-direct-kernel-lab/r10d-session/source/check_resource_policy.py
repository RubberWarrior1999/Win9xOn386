"""Boundary controls exercise user storage rules without allocating test images."""
from unittest.mock import patch
import json
import resources as R
cases=[('safe_image',68e9,1e9,528e6,True,True),('projected_below35',35.2e9,1e9,528e6,True,False),('below35_image',34e9,1e9,10e6,True,False),('below35_static',34e9,1e9,1000,False,True),('at25_bulk',25e9,1e9,20e6,False,False),('below25_SMT',24e9,1e9,1000,False,True),('reserve_projected',10.1e9,1e9,200e6,False,False),('below10_readonly',9e9,1e9,0,False,True),('below10_growth',9e9,1e9,1000,False,False),('project_growth_limit',60e9,4.99e9,20e6,False,False)]
base=json.loads((R.O/'resource-baseline.json').read_text());rows=[]
for name,free,growth,worst,large,expected in cases:
 fake={'SSD_free_bytes':int(free),'session_allocated_bytes':int(growth)+base['initial_session_allocated_bytes']}
 with patch.object(R,'sample',return_value=fake):
  try:R.require(name,int(worst),large);actual=True;reason=None
  except RuntimeError as e:actual=False;reason=str(e)
 assert actual==expected,(name,actual,expected)
 rows.append({'control':name,'expected_allowed':expected,'actual_allowed':actual,'reason':reason})
(R.O/'resource-policy-controls.json').write_text(json.dumps({'passed':len(rows),'real_test_disk_bytes_allocated':0,'controls':rows},indent=2))
print('Passed',len(rows),'storage-policy boundary controls; zero test image allocations',flush=True)
