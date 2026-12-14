import pathlib,subprocess,json,sys,shutil,tempfile,re
from unittest.mock import patch
import importlib.util
from pathlib import Path
repo=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as wd:
    d=Path(wd).resolve(); root=d/'DevHub-UI';root.mkdir()
    script=root/'hub.py'
    shutil.copy2(repo/'DevHub-UI/hub.py',script)
    page=(repo/'DevHub.html').read_text(encoding='utf-8')
    (d/'DevHub.html').write_text(re.sub(r'(<script id="initial" type="application/json">).*?(</script>)',r'\1{}\2',page,flags=re.S))
    def execute(*args,ok=True):
        res=subprocess.run([sys.executable,str(script),*args],capture_output=True,text=True)
        assert bool(res.returncode)==(not ok),(args,res.stderr)
        if not ok:return
        h=(d/'DevHub.html').read_text()
        embed=re.search(r'<script id="initial" type="application/json">(.*?)</script>',h,re.S)[1]
        feed=(root/'feed.js').read_text().removeprefix('window.devhubUpdate(').removesuffix(');\n')
        assert json.loads(embed)==json.loads(feed) and h.count('</script>')==2
        return json.loads(feed)
    x=execute('start','TMP-01','Thử </script><script>','--no-open');assert len(x['runs'])==1 and x['runs'][0]['agents'][0]['task']
    (root/'feed.js').unlink()
    assert execute('show','TMP-01','--no-open')['current']=='TMP-01'
    execute('start','TMP-01','Duplicate','--no-open',ok=False)
    execute('stage','TMP-01','1','done','Đã nhận')
    execute('report','TMP-01','QA','4','blocked','Thiếu thiết bị','--phase','blocked')
    execute('report','TMP-01','QA','0','done','Sai bước',ok=False)
    file=d/'test.md';file.write_text('# Initial\n\n</script> & more')
    def add(name,ok):return execute('add','TMP-01','QA','4',name,'Báo cáo giả',ok=ok)
    add('../test.md',False);add('DevHub-UI/feed.js',False)
    alias=d/'alias.md';alias.symlink_to(file);add('alias.md',False)
    (d/'DevHub-20-tinh-huong.md').write_text('fixture');add('DevHub-20-tinh-huong.md',False)
    add('test.md',True);s=add('test.md',True)['runs'][0];assert len(s['files'])==1 and len(s['agents'])==2 and s['steps'][3]['state']=='blocked'
    file.write_text('New');s=execute('sync','TMP-01')['runs'][0];assert s['files'][0]['content']=='New'
    file.unlink();s=execute('sync','TMP-01')['runs'][0];assert s['files'][0]['content'] is None
    execute('remove','TMP-01','test.md')
    x=execute('start','TMP-02','Second','--no-open');assert len(x['runs'])==2 and x['current']=='TMP-02'
    assert execute('show','TMP-01','--no-open')['current']=='TMP-01'
    spec=importlib.util.spec_from_file_location('devhub',script)
    hub=importlib.util.module_from_spec(spec);spec.loader.exec_module(hub)
    with patch.object(hub.webbrowser,'open',return_value=True) as op,patch.object(sys,'argv',['hub.py','start','TMP-03','Opening']):
        hub.main()
        op.assert_called_once_with((d/'DevHub.html').as_uri()+'#TMP-03')
    print('PASS · start, mock open, duplicate, restricted paths, sync, remove, resume, multi-agent, blocked, JSON consistency')
