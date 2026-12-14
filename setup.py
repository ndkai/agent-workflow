"""Build the offline dashboard locally. Never import another user's data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / 'DevHub.html'
FEED = ROOT / 'DevHub-UI' / 'feed.js'
LOG = ROOT / 'DevHub-nhat-ky.md'
MARKER = '<script id="initial" type="application/json">'


def build():
    page = (ROOT / 'src' / 'frame.html').read_text(encoding='utf-8')
    script = (ROOT / 'src' / 'ui.js').read_text(encoding='utf-8')
    if page.count('__SCRIPT__') != 1 or page.count('__STATE__') != 1:
        raise ValueError('Thiếu vùng mã nguồn hoặc vùng dữ liệu.')
    if PAGE.exists() or FEED.exists():
        print('Đã có dữ liệu cục bộ. Giữ nguyên dashboard và lịch sử hiện tại.')
        return
    # Only local, public starter information. No files or personal history.
    run = dict(id='WELCOME', title='Khám phá DevHub', project='DevHub', created=None, updated=None,
               steps=[dict(name=name, state='queued', note='', at=None)
                      for name in ['Tiếp nhận','Lập kế hoạch','Thực hiện','Kiểm thử','Review']],
               agents=[], files=[], events=[])
    data = dict(revision=0, current=run['id'], runs=[run])
    content = page.replace('__STATE__', json.dumps(data, ensure_ascii=False)).replace('__SCRIPT__', script)
    if MARKER not in content or content.count('</script>') != 2:
        raise ValueError('Cấu trúc trang không hợp lệ.')
    with PAGE.open('x', encoding='utf-8') as f:
        f.write(content)
    print('Đã tạo DevHub.html. Dùng hub.py start cho công việc mới.')


if __name__ == '__main__':
    build()
    if not LOG.exists():
        with LOG.open('x', encoding='utf-8') as f:
            f.write('# DevHub · Nhật ký cục bộ\n\n| Mốc | Bản và nguồn | Phân loại | Quan sát và tác động | Xử lý, bằng chứng hoặc việc còn mở |\n|---|---|---|---|---|\n')
