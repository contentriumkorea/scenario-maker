"""Build native skill and complete web-knowledge downloads; standard library only."""
from __future__ import annotations

import argparse
import hashlib
import io
import re
import zipfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRECTORIES = ('agents', 'assets', 'references', 'scripts')
EXTENSIONS = {'.md', '.yaml', '.json', '.py', '.ps1', '.docx'}


def payload(root: Path = ROOT) -> dict[str, bytes]:
    root = root.resolve()
    candidates = [root/'SKILL.md', root/'requirements.txt']
    for name in DIRECTORIES:
        candidates.extend(p for p in (root/name).rglob('*') if '__pycache__' not in p.parts)
    contents = {}
    for path in sorted(candidates):
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError(f'Skill resource escapes root: {path}')
        if path.is_dir():
            continue
        if path.name != 'requirements.txt' and path.suffix not in EXTENSIONS:
            raise ValueError(f'Unexpected skill resource: {path.name}')
        contents[path.relative_to(root).as_posix()] = path.read_bytes()
    return contents


def build(output: Path, timestamp: str, root: Path = ROOT) -> list[Path]:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}'\d{2}", timestamp):
        raise ValueError("Timestamp must be YYYY-MM-DD HH'mm")
    datetime.strptime(timestamp, "%Y-%m-%d %H'%M")
    files = payload(root)
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            entry = zipfile.ZipInfo('scenario-maker/'+name, (2020,1,1,0,0,0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)

    instructions = (root/'web/assistant-instructions.md').read_bytes()
    knowledge = [
        '# SCENARIO MAKER — Knowledge\n\n',
        '제작: 콘텐츠리움(Contentrium). 아래는 집필 규칙과 자료의 전체 텍스트다.\n',
        '짧은 Web Instructions를 지침 칸에 넣고 이 파일은 지식 자료로 첨부한다.\n',
        '`File: 경로`는 이 문서 안의 가상 파일이다. 로컬 파일이 존재하거나 코드가 실행된다는 뜻은 아니다.\n',
        'agents/openai.yaml은 선택적 Codex 표시 정보라 이 지식 파일에서 제외한다.\n',
        '편집 가능한 DOCX 견본은 별도의 설치 ZIP에 있으며, 이 파일에는 재생성에 필요한 JSON과 코드가 포함된다.\n\n',
        '## 자료 목차\n\n'
    ]
    text_files = ['SKILL.md', *sorted(n for n in files if n.startswith('references/')),
                  *sorted(n for n in files if n.startswith('assets/') and n.endswith('.json')),
                  'requirements.txt', *sorted(n for n in files if n.startswith('scripts/'))]
    for name in text_files:
        knowledge.append(f'- `File: {name}`\n')
    for name in text_files:
        body = files[name].decode('utf-8').replace('\r\n','\n').strip()
        knowledge.append(f'\n---\n\n## File: {name}\n\n')
        if Path(name).suffix in {'.py','.ps1','.json','.txt'}:
            language = {'.py':'python','.ps1':'powershell','.json':'json','.txt':'text'}[Path(name).suffix]
            knowledge.append(f'````{language}\n{body}\n````\n')
        else:
            knowledge.append(body+'\n')

    artifacts = {
        f'{timestamp} SCENARIO MAKER.zip': stream.getvalue(),
        f'{timestamp} SCENARIO MAKER Web Instructions.md': instructions,
        f'{timestamp} SCENARIO MAKER Knowledge.md': ''.join(knowledge).encode('utf-8'),
    }
    artifacts['SHA256SUMS.txt'] = ''.join(
        f'{hashlib.sha256(data).hexdigest()}  {name}\n' for name,data in artifacts.items()).encode('utf-8')
    for name in artifacts:
        if (output/name).exists():
            raise FileExistsError(f'Refusing to overwrite existing release: {name}')
    output.mkdir(parents=True, exist_ok=True)
    for name,data in artifacts.items():
        with (output/name).open('xb') as handle:
            handle.write(data)
    return [output/name for name in artifacts]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT/'dist')
    parser.add_argument('--timestamp', default=datetime.now().astimezone().strftime("%Y-%m-%d %H'%M"))
    args = parser.parse_args()
    for path in build(args.output_dir, args.timestamp):
        print(path)
