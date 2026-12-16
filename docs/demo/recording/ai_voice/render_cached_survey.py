"""Render make_video.py but take the survey from the committed docs/demo/runs snapshot (2026-12-13: 120 networks,
12 MUST failures, 88 with findings) instead of re-running it live, so the visuals match the narration numbers."""
import collections, json, runpy, sys
from pathlib import Path
MV = Path('/workspace/earn/agenticweb/entry/docs/demo/make_video.py')
sys.argv = [str(MV)]
g = runpy.run_path(str(MV), run_name='mv')
RUNS = g['RUNS']
def cached_survey():
    out = json.loads((RUNS / 'survey.json').read_text())
    must_fail, issue_any, unreadable = [], 0, 0
    fail_ids = collections.Counter()
    for o in out:
        checks = (o['report'] or {}).get('checks', [])
        f = [c['id'] for c in checks if c['status'] == 'fail' and c['level'] == 'must']
        if o['report'] is None or f:
            must_fail.append((o['name'], f or ['no report']))
        fail_ids.update(f)
        if any(c['id'] in ('MAN-01', 'MAN-02', 'NET-01', 'NET-02') for c in checks if c['status'] == 'fail'):
            unreadable += 1
        if any(c['status'] in ('fail', 'warn') for c in checks):
            issue_any += 1
    return {'n': len(out), 'must_fail': must_fail, 'fail_ids': fail_ids, 'issue_any': issue_any,
            'unreadable': unreadable, 'checked_at': (out[0]['report'] or {}).get('checkedAt', '')}
g['main'].__globals__['survey'] = cached_survey
# GitHub issue API was rate-limited (403); serve the committed issue state from runs/summary.json instead.
_issue = json.loads((RUNS / 'summary.json').read_text())['issue']
class _Resp:
    def read(self):
        return json.dumps({'state': _issue['state'], 'created_at': _issue['created'], 'title': _issue['title'],
                           'comments': _issue['comments'], 'closed_at': _issue.get('closed') or None}).encode()
_orig = g['urllib'].request.urlopen
def _urlopen(url, *a, **k):
    if 'issues/52' in str(url):
        return _Resp()
    return _orig(url, *a, **k)
g['urllib'].request.urlopen = _urlopen
g['main']()
