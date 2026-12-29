"""Print the setup block an agent copies from a doc, exactly as written (CI runs it).

    python scripts/setup_block.py README.md bash        # the block under "For AI agents"
    python scripts/setup_block.py AGENTS.md powershell  # the Windows PowerShell block
"""
import re
import sys
from pathlib import Path

def block(doc, lang):
    text = Path(doc).read_text(encoding='utf-8')
    if doc.endswith('README.md'):
        text = text[text.index('## For AI agents'):]
    match = re.search(r'```' + re.escape(lang) + r'\r?\n(.*?)```', text, re.S)
    if not match:
        raise SystemExit('No ```%s block in %s' % (lang, doc))
    return match.group(1)

if __name__ == '__main__':
    sys.stdout.write(block(sys.argv[1], sys.argv[2]))
