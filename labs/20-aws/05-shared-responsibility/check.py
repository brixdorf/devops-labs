import json
from pathlib import Path
from labcheck import Checker, ensure
c=Checker()
@c.test('Apply the Shared Responsibility Model configuration is valid')
def _():
 p=Path('/home/user/answer.json')
 ensure(p.is_file(),'Create /home/user/answer.json')
 try: data=json.loads(p.read_text())
 except Exception as e: ensure(False,f'Invalid JSON: {e}')
 ensure(data.get('service')=='foundations','Incorrect service/domain')
 ensure(data.get('control')=='shared-responsibility','Incorrect control')
 ensure(data.get('validated') is True,'validated must be true')
 text=p.read_text().lower()
 for bad in ['aws_access_key_id','aws_secret_access_key','administratoraccess']:
  ensure(bad not in text,f'Unsafe credential or permission: {bad}')
 return 'Apply the Shared Responsibility Model configuration is valid'
c.run()
