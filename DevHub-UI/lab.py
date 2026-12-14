#!/usr/bin/env python3
"""Bài thực hành DevHub 0.10. Chỉ ghi vào một thư mục mới, không mở trình duyệt."""
import argparse
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile

SOURCE = Path(__file__).resolve().parent
MARKER = '<script id="initial" type="application/json">'
PREFIX = 'window.devhubUpdate('
RUN = 'LAB-01'


def expect(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def blank_page():
    """Lấy phần giao diện, bỏ toàn bộ dữ liệu thật trước khi ghi bản sao."""
    html = (SOURCE.parent / 'DevHub.html').read_text(encoding='utf-8')
    expect(html.count(MARKER) == 1, 'Cấu trúc HTML đã đổi, cần kiểm tra lại phần initial.')
    before, _, remainder = html.partition(MARKER)
    _, end, after = remainder.partition('</script>')
    expect(bool(end), 'Không tìm thấy thẻ đóng của initial.')
    return before + MARKER + '{}' + end + after


def prepare(dest):
    # mkdir mặc định từ chối thư mục đã tồn tại.
    dest.mkdir(mode=0o700)
    (dest / 'DevHub-UI').mkdir()
    shutil.copyfile(SOURCE / 'hub.py', dest / 'DevHub-UI' / 'hub.py')
    (dest / 'DevHub.html').write_text(blank_page(), encoding='utf-8')
    (dest / 'e2e.md').write_text('# Dữ liệu giả\n\nChưa kiểm tra iOS.\n', encoding='utf-8')


def read_data(dest):
    raw = (dest / 'DevHub-UI' / 'feed.js').read_text(encoding='utf-8')
    expect(raw.startswith(PREFIX) and raw.endswith(');\n'), 'Sai dạng feed.')
    data = json.loads(raw[len(PREFIX):-3])
    page = (dest / 'DevHub.html').read_text(encoding='utf-8')
    embedded = json.loads(page.split(MARKER, 1)[1].split('</script>', 1)[0])
    expect(data == embedded, 'Hai bản dữ liệu chưa khớp.')
    expect([r['id'] for r in data['runs']] == [RUN], 'Có dữ liệu ngoài bài tập.')
    return data


def execute(dest, *arguments):
    args = ['DevHub-UI/hub.py', *map(str, arguments)]
    subprocess.run([sys.executable, *args], cwd=dest, check=True, stdout=subprocess.DEVNULL)
    return read_data(dest)


def setup(dest):
    prepare(dest)
    execute(dest, 'start', RUN, 'Lý do hủy đơn', '--agent', 'Lead', '--no-open')
    for step, note in enumerate(['Nhận yêu cầu giả', 'Chốt tiêu chí giả', 'Có bản thử giả'], 1):
        execute(dest, 'report', RUN, 'Lead', step, 'done', note, '--phase', 'done')
    execute(dest, 'report', RUN, 'QA', 4, 'active', 'Kiểm tra hai nền tảng', '--phase', 'active')
    return execute(dest, 'add', RUN, 'QA', 4, 'e2e.md', 'Kết quả E2E giả lập', '--state', 'draft')


def examples(dest):
    first = setup(dest)
    frames = []

    def capture(title, data, cmd, qa, phase, count):
        run = data['runs'][0]
        agent = next(a for a in run['agents'] if a['name'] == 'QA')
        actual = (agent['state'], run['steps'][3]['state'],
                  sum(s['state'] == 'done' for s in run['steps']))
        expect(actual == (qa, phase, count), f'{title} sai kết quả {actual}')
        frames.append(dict(title=title, revision=data['revision'], command=cmd,
                           run=run, completed=count))

    capture('Đang kiểm tra', first, 'python3 DevHub-UI/lab.py --out lab-01',
            'active', 'active', 3)
    for label, opts, phase in [('Chỉ đổi QA', [], 'active'),
                                ('Chặn cả chặng', ['--phase', 'blocked'], 'blocked')]:
        args = ['report', RUN, 'QA', '4', 'blocked', 'Mất kết nối iOS', *opts]
        capture(label, execute(dest, *args), shlex.join(['python3', 'DevHub-UI/hub.py', *args]),
                'blocked', phase, 3)

    # Dữ liệu giả cho thấy sửa tệp trên đĩa và cập nhật artifact là hai bước.
    (dest / 'e2e.md').write_text('# Dữ liệu giả\n\nĐã đối chiếu cả Android và iOS.\n', encoding='utf-8')
    old = read_data(dest)['runs'][0]['files'][0]
    expect('Chưa kiểm tra' in old['content'], 'Bản cũ phải còn nguyên trước sync.')
    synced = execute(dest, 'sync', RUN)
    f = synced['runs'][0]['files'][0]
    expect('Đã đối chiếu' in f['content'] and f['state'] == 'draft', 'sync chỉ làm mới nội dung.')
    execute(dest, 'add', RUN, 'QA', 4, 'e2e.md', 'Kết quả E2E giả lập', '--state', 'ready')
    cmd = 'python3 DevHub-UI/hub.py '
    args = ['report', RUN, 'QA', '4', 'done', 'Đã đối chiếu dữ liệu giả', '--phase', 'done']
    capture('Xong kiểm thử', execute(dest, *args), cmd + shlex.join(args), 'done', 'done', 4)
    for title, state, note, total in [('Chờ review', 'review', 'Chờ người duyệt giả lập', 4),
                                       ('Đã duyệt', 'done', 'Đã duyệt trong bài tập', 5)]:
        args = ['report', RUN, 'Lead', '5', state, note, '--phase', state]
        capture(title, execute(dest, *args), cmd + shlex.join(args), 'done', 'done', total)
    expect(len(frames[-1]['run']['files']) == 1, 'Đăng ký lại cùng tệp không được tạo bản trùng.')
    return frames


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--out', type=Path, help='Tạo thư mục mới và dừng ở mốc đầu để tự thử.')
    group.add_argument('--json', action='store_true', help='In sáu mốc dữ liệu giả dạng JSON.')
    args = parser.parse_args()
    if args.out is not None:
        dest = args.out.absolute()
        setup(dest)
        print('Đã tạo', dest)
        print('Dùng thư mục này cho mọi lệnh tiếp theo.')
        print('cd', shlex.quote(str(dest)))
        print('Trạng thái ban đầu · 3/5 · QA active · bước 4 active')
        return
    with tempfile.TemporaryDirectory(prefix='devhub-lab-') as tmp:
        frames = examples(Path(tmp) / 'sandbox')
        if args.json:
            print(json.dumps(frames, ensure_ascii=False))
            return
        for fr in frames:
            r = fr['run']
            qa = next(a for a in r['agents'] if a['name'] == 'QA')
            print(f"{fr['title']:18} · QA {qa['state']:7} · bước 4 {r['steps'][3]['state']:7} · "
                  f"bước 5 {r['steps'][4]['state']:7} · {fr['completed']}/5")
        print('Đạt 6 mốc. Đã đối chiếu feed với HTML, thử sync và đăng ký lại artifact.')
        print('Đây là báo cáo giả. Chưa chạy ứng dụng hoặc thiết bị.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f'Bài tập dừng · {error}')
