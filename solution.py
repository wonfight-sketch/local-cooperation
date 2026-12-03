from pathlib import Path
import argparse
import re
import shutil

def main():
    parser = argparse.ArgumentParser(description='신청서를 지자체별 폴더에 복사 분류')
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    output = args.output or args.source / '분류결과'
    count = errors = 0
    for file in sorted(args.source.glob('신청서_*.md')):
        try:
            content = file.read_text(encoding='utf-8-sig')
            match = re.search(r'<!--\s*지자체:\s*([^\n<>]+?)\s*-->', content) or re.search(r'^-\s*지자체:\s*([^\n]+)', content, re.M)
            if not match or not re.fullmatch(r'[가-힣A-Za-z0-9 _-]+', match.group(1).strip()):
                raise ValueError('지자체명 확인 필요')
            dest = output / match.group(1).strip() / file.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() and dest.read_bytes() != file.read_bytes():
                raise ValueError('동일 파일명에 다른 내용 존재')
            if not dest.exists():
                shutil.copy2(file, dest)
            count += 1
            print(f'[OK] {file.name} -> {dest.parent.name}/')
        except (OSError, UnicodeError, ValueError) as exc:
            errors += 1
            print(f'[ERROR] {file.name}: {exc}')
    print(f'분류 완료: {count}건 / 오류: {errors}건')
    return 1 if errors or not count else 0

if __name__ == '__main__':
    raise SystemExit(main())
