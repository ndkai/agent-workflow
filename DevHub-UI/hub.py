#!/usr/bin/env python3
"""DevHub – publish local, single-writer workflow reports. Python 3.9+, stdlib only."""
from pathlib import Path
import argparse, datetime, json, os, re, sys, tempfile, urllib.parse, webbrowser
try:
    import fcntl
except ImportError:
    fcntl = None

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
PAGE = ROOT / "DevHub.html"
FEED = BASE / "feed.js"
PREFIX = "window.devhubUpdate("
SUFFIX = ");\n"
STATES = ("queued", "active", "blocked", "review", "done")
START_TAG = '<script id="initial" type="application/json">'
DEFAULT = ["Tiếp nhận", "Lập kế hoạch", "Thực hiện", "Kiểm thử", "Review"]
def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def require(condition, why):
    if not condition:
        raise ValueError(why)
def desc(value):
    value = value.strip()
    require(0 < len(value) <= 500, 'Nội dung phải có 1–500 ký tự.')
    return value
def atomic(path, content):
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as f:
            f.write(content)
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)
def load():
    if not FEED.exists():
        # Recover the embedded copy rather than overwriting existing workflows.
        saved=PAGE.read_text(encoding='utf-8').partition(START_TAG)[2].partition('</script>')[0]
        data=json.loads(saved)
        if data:
            require(isinstance(data.get('runs'),list) and 'revision' in data,'Bản lưu không hợp lệ.')
            return data
        return dict(revision=0, current='', runs=[])
    source=FEED.read_text(encoding='utf-8')
    require(source.startswith(PREFIX) and source.endswith(SUFFIX), 'Nguồn trạng thái không hợp lệ.')
    return json.loads(source[len(PREFIX):-len(SUFFIX)])
def save(data):
    data['revision'] += 1
    payload=json.dumps(data, separators=(',',':'), ensure_ascii=False).replace('<',r'\u003c').replace('>',r'\u003e').replace('&',r'\u0026')
    template=PAGE.read_text(encoding='utf-8')
    head, mark, after=template.partition(START_TAG)
    _, end, tail=after.partition('</script>')
    require(mark and end,'Không tìm thấy vùng dữ liệu DevHub.html.')
    atomic(FEED,PREFIX+payload+SUFFIX)
    atomic(PAGE,head+mark+payload+end+tail)
def file_data(name):
    rel=Path(name)
    require(not rel.is_absolute() and '..' not in rel.parts and rel.parts,'Cần đường dẫn tương đối từ thư mục chứa DevHub.html.')
    require(rel.suffix.lower() in ('.md','.txt','.json','.diff','.csv'), 'Chỉ hỗ trợ bản tóm tắt văn bản đã lọc.')
    require(all(not x.startswith('.') for x in rel.parts) and rel.name not in ('DevHub-20-tinh-huong.md','DevHub-dau-vao.md'), 'Không đưa dữ liệu riêng của phiên chấm vào bảng.')
    path=ROOT/rel
    require(path.resolve()==path and path.is_file(),'Tệp không có sẵn hoặc là liên kết.')
    stat=path.stat()
    require(stat.st_size<=160000, 'Tệp trên 160 KB. Hãy dùng bản tóm tắt.')
    content=path.read_bytes().decode('utf-8')
    require('\0' not in content, 'Không hỗ trợ tệp nhị phân.')
    return dict(file=rel.as_posix(),size=stat.st_size,content=content,
                modified=datetime.datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(timespec='seconds'))
def getrun(data,rid):
    r=next((x for x in data['runs'] if x['id']==rid),None)
    require(r is not None,'Không tìm thấy workflow.')
    return r
def find(seq, key, value):
    return next((x for x in seq if x[key]==value), None)
def event(r,kind,actor,msg,step,ref=''):
    r['updated']=now()
    r['events'].insert(0,dict(kind=kind,actor=actor,msg=msg,step=step,at=r['updated'],ref=ref))
def perform(args,data):
    cmd=args.command
    if cmd=='start':
        require(re.fullmatch('[A-Za-z0-9][A-Za-z0-9._-]{0,47}',args.id) and args.id!='demo','Mã workflow không hợp lệ.')
        require(not find(data['runs'],'id',args.id),'Mã đã có. Dùng show để mở lại, hoặc mã khác cho lượt mới.')
        stages = [desc(x) for x in args.steps] if args.steps else DEFAULT
        require(1<=len(stages)<=8,'Cần từ 1 đến 8 bước.')
        t=now()
        r=dict(id=args.id,title=args.title,project=args.project,created=t,updated=t,
               steps=[dict(name=name,state='queued',note='',at=None) for name in stages],
               agents=[],files=[],events=[])
        data['runs'].insert(0,r)
        data['current']=args.id
        r['steps'][0].update(state='active',note=args.task,at=t)
        r['agents'].append(dict(name=args.agent,role=args.role,step=1,state='active',task=args.task,at=t))
        event(r,'start',args.agent,args.task,1)
        return
    r=getrun(data,args.id)
    if cmd=='show':
        data['current']=args.id
        return
    if cmd=='sync':
        changed=0
        for f in r['files']:
            try:
                raw=file_data(f['file'])
            except (OSError,ValueError):
                raw=dict(file=f['file'],size=0,content=None,modified=None)
            if any(f.get(k)!=v for k,v in raw.items()):
                f.update(raw)
                changed+=1
        if changed:
            event(r,'sync','DevHub',f'Cập nhật {changed} artifact đã đăng ký.',0)
        return
    if cmd=='remove':
        f=find(r['files'],'file',args.file)
        require(f,'Không tìm thấy artifact.')
        r['files'].remove(f)
        event(r,'sync','DevHub','Gỡ artifact khỏi bảng theo dõi.',f['step'])
        return
    step=args.step
    require(1<=step<=len(r['steps']), 'Bước không tồn tại.')
    row=r['steps'][step-1]
    if cmd=='report':
        a=find(r['agents'],'name',args.agent)
        if not a:
            a=dict(name=args.agent,role='Agent')
            r['agents'].append(a)
        a.update(step=step,state=args.state,task=args.message,at=now())
        if args.role:
            a['role']=args.role
        if args.phase:
            row.update(state=args.phase,note=args.message,at=a['at'])
        event(r,'agent',args.agent,args.message,step,args.agent)
    elif cmd=='stage':
        row.update(state=args.state,note=args.message,at=now())
        event(r,'stage',args.actor,args.message,step)
    elif cmd=='add':
        require(find(r['agents'],'name',args.agent),'Agent chưa đăng ký. Dùng report trước.')
        raw=file_data(args.file)
        f=find(r['files'],'file',raw['file'])
        action='Cập nhật' if f else 'Thêm'
        if not f:
            f={}
            r['files'].append(f)
        f.update(raw,title=args.title,owner=args.agent,step=step,state=args.state,at=now())
        event(r,'file',args.agent,f'{action} artifact “{args.title}”.',step,f['file'])

def parse():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_subparsers(dest='command',required=True)
    for cmd in ('start','show','stage','report','add','sync','remove'):
        a=group.add_parser(cmd)
        a.add_argument('id',type=desc)
        if cmd in ('start','show'):
            a.add_argument('--no-open',action='store_true')
        if cmd=='start':
            a.add_argument('title',type=desc)
            a.add_argument('--steps',nargs='+',type=desc)
            a.add_argument('--project',type=desc,default='DevHub')
            a.add_argument('--agent',type=desc,default='Codex')
            a.add_argument('--role',type=desc,default='Điều phối')
            a.add_argument('--task',type=desc,default='Tiếp nhận yêu cầu và xác định phạm vi.')
        if cmd in ('report','add'):
            a.add_argument('agent',type=desc)
        if cmd in ('report','stage','add'):
            a.add_argument('step',type=int)
        if cmd in ('stage','report'):
            a.add_argument('state',choices=STATES)
            a.add_argument('message',type=desc)
        if cmd=='report':
            a.add_argument('--role',type=desc)
            a.add_argument('--phase',choices=STATES,help='Cập nhật cả trạng thái của bước khi đã xác minh.')
        if cmd=='stage':
            a.add_argument('--actor',type=desc,default='Điều phối')
        if cmd in ('add','remove'):
            a.add_argument('file',type=desc)
        if cmd=='add':
            a.add_argument('title',type=desc)
            a.add_argument('--state',choices=('ready','draft','review'),default='ready')
    return p.parse_args()

def main():
    args=parse()
    with open(__file__,'rb') as lock:
        if fcntl:
            fcntl.flock(lock,fcntl.LOCK_EX)
        data=load()
        perform(args,data)
        save(data)
    url=PAGE.as_uri()+'#'+urllib.parse.quote(args.id)
    print(url)
    if args.command in ('show','start') and not args.no_open:
        if not webbrowser.open(url):
            print('Mở liên kết trên trong trình duyệt.',file=sys.stderr)
if __name__=='__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit('DevHub · '+str(e))
