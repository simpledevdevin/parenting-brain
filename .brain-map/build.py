#!/usr/bin/env python3
"""Rebuild the Parenting Brain Map page from this repo and its git history.

Usage: python3 -I .brain-map/build.py [repo_dir] [out_file]
Reads only file names, links, word counts, ## headings, index.md summaries
and Resources link titles/takeaways. Writes one self-contained HTML page.
"""
import json, re, subprocess, sys, os

REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..'))
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, '.brain-map', 'dist', 'index.html')
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template.html')

ROOT_SUMMARY = {
    'CLAUDE.md': "The vault's rulebook: privacy first, folders, page categories, and how to ingest sources, capture moments, save links and run health checks.",
    'user.md': 'Who we are as a family: our values, rhythm, current challenges and goals.',
    'soul.md': 'How Claude should think and write here: warm, plain, no guilt, practical over perfect, connection first.',
    'README.md': 'A short welcome: what the vault is, how to use it, and the privacy rules.',
    'Welcome.md': "Obsidian's starter note that came with the new vault.",
}
CATS = {'kids': 'kid', 'topics': 'topic', 'strategies': 'strat', 'milestones': 'mile',
        'activities and ideas': 'act', 'resources': 'res', 'sources': 'src'}


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True, check=True).stdout


def nid(path):
    if path.startswith('wiki/'):
        return path[5:-3]
    if path.startswith('raw-sources/'):
        return 'raw: ' + path[12:-3]
    return path


def tracked(path):
    if not path.endswith('.md') or path.startswith('.'):
        return False
    return '/' not in path or path.startswith('wiki/') or path.startswith('raw-sources/')


def links_in(text):
    return sorted(set(l.strip() for l in re.findall(r'\[\[([^\]|#]+)', text)))


def headings(text):
    out = []
    for h in re.findall(r'^##\s+(.+)$', strip_code(text), re.M):
        h = re.sub(r'\s*\([^)]*\)', '', h).strip()
        if h and h not in out and h.lower() != 'entry format':
            out.append(h)
    return out


def strip_code(text):
    return re.sub(r'```.*?```', '', text, flags=re.S)


def first_sentence(s, n=150):
    s = re.sub(r'\s*\(\d{4}-\d{2}-\d{2}\)\s*$', '', s.strip())
    s = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]', r'\1', s)
    for m in re.finditer(r'[.!?](?=\s|$)', s):
        if not re.search(r'\b(?:Dr|Mr|Mrs|Ms|St|e\.g|i\.e|vs)\.$', s[:m.end()]):
            s = s[:m.end()]
            break
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def leaves_in(text):
    """Saved links and books on the Resources page: (title, section, url, takeaway)."""
    out, sec = [], ''
    for line in strip_code(text).splitlines():
        m = re.match(r'^##\s+(.+)', line)
        if m:
            sec = m.group(1).strip()
            continue
        if sec.lower() == 'entry format':
            continue
        m = re.match(r'^-\s+\[([^\]]+)\]\((https?://[^)\s]+)\)\s*:?\s*(.*)', line)
        if m and 'example.com' not in m.group(2):
            out.append((m.group(1).strip(), sec, m.group(2), first_sentence(m.group(3))))
            continue
        m = re.match(r'^-\s+\*\*([^*]+)\*\*[^:]*:\s*(.*)', line)
        if m:
            out.append((m.group(1).strip(), sec, '', first_sentence(m.group(2))))
    return out


def index_info(text):
    groups, sums, cat = {}, {}, None
    for line in text.splitlines():
        m = re.match(r'^##\s+(.+)', line)
        if m:
            cat = CATS.get(m.group(1).strip().lower())
            continue
        m = re.match(r'^-\s+\[\[([^\]|]+)\]\]\s*:?\s*(.*)', line)
        if m and cat:
            groups[m.group(1)] = cat
            sums[m.group(1)] = m.group(2).strip()[:240]
    return groups, sums


def main():
    commits = [l.split('|', 2) for l in git('log', '--reverse', '--first-parent', '--format=%H|%aI|%s').splitlines()]
    steps, last_change, prev_blobs = [], {}, {}
    meta = {}
    for h, date, msg in commits:
        blobs = {}
        for row in git('ls-tree', '-r', h).splitlines():
            info, path = row.split('\t', 1)
            if tracked(path):
                blobs[path] = info.split()[2]
        files, out, lv = {}, {}, []
        for path, blob in blobs.items():
            i = nid(path)
            if prev_blobs.get(path) != blob:
                last_change[i] = date
            text = git('cat-file', '-p', blob)
            files[i] = len(text.split())
            out[i] = links_in(text)
            meta.setdefault(i, {})['path'] = path
            hs = headings(text)
            meta[i]['secs'] = hs[-12:] if i == 'log' else hs[:12]
            if i == 'Resources':
                for t, sec, url, take in leaves_in(text):
                    meta['link: ' + t] = {'leaf': 1, 'title': t, 'sec': sec, 'url': url, 'sum': take}
                    lv.append('link: ' + t)
            if i == 'index':
                g, s = index_info(text)
                for k in g:
                    meta.setdefault(k, {}).update(g=g[k], sum=s[k])
            if i not in ROOT_SUMMARY and path.startswith(('wiki/', 'raw-sources/')) and 'fallback' not in meta[i]:
                body = [l for l in text.splitlines() if l.strip() and not l.startswith('#')]
                meta[i]['fallback'] = first_sentence(body[0]) if body else ''
        ids = set(files)
        out = {k: [t for t in v if t in ids and t != k] for k, v in out.items()}
        msg = 'Obsidian auto-backup' if msg.startswith('vault backup') else msg
        if msg.startswith('Merge'):
            side = git('log', '--format=%s', f'{h}^1..{h}^2').splitlines()
            msg = side[0] if side else msg
        step = {'d': date, 'm': msg, 'f': files, 'o': {k: v for k, v in out.items() if v},
                'lv': sorted(set(lv)), 'ch': {k: last_change[k] for k in files}}
        if steps and all(steps[-1][k] == step[k] for k in ('f', 'o', 'lv')):
            steps[-1]['ch'] = step['ch']
        else:
            steps.append(step)
        prev_blobs = blobs

    nodes = []
    for i, m in meta.items():
        if m.get('leaf'):
            continue
        path = m['path']
        if i in ('index', 'log'):
            g = 'hub'
        elif '/' not in path:
            g = 'guide'
        elif path.startswith('raw-sources/'):
            g = 'src'
        else:
            g = m.get('g', 'topic')
        s = ROOT_SUMMARY.get(i) or m.get('sum') or m.get('fallback') or ''
        if i == 'index':
            s = 'The table of contents: every wiki page with a one-line summary, grouped by category.'
        if i == 'log':
            s = 'A diary of every change to the vault: builds, interviews, saved links and quick captures.'
        nodes.append({'id': i, 'g': g, 'path': path, 'sum': s, 'secs': m.get('secs', [])})
    leaves = [{'id': i, 'title': m['title'], 'sec': m['sec'], 'url': m['url'], 'sum': m['sum']}
              for i, m in meta.items() if m.get('leaf')]
    data = {'built': commits[-1][1], 'nodes': nodes, 'leaves': leaves, 'T': steps}
    js = json.dumps(data, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
    html = open(TEMPLATE, encoding='utf-8').read().replace('/*DATA*/null', js)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(html)
    print(f'{OUT}: {len(nodes)} files, {len(leaves)} saved links, {len(steps)} steps')


if __name__ == '__main__':
    main()
