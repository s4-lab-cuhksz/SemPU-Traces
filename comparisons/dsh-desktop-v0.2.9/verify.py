"""Verify both SemPU v0.2.9 desktop pairs offline with Python 3. No model or grader calls."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parent


def require(ok, label):
    if not ok:
        raise ValueError(label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def verify_manifest(body, read):
    names = set()
    for row in body.decode().splitlines():
        value, name = row.split('  ', 1)
        require(name not in names and '..' not in name and not name.startswith('/'), name)
        require(digest(read(name)) == value, name)
        names.add(name)
    return names


def rows(root, name):
    with (root / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def verify_wave(z, idx, w, calls, tools, files):
    def read(name):
        return z.read('wave-%d/' % idx + name)
    orders = json.loads(read('fork.json'))['orders']
    planned = {o['id'] for o in orders}
    events = [json.loads(line) for line in read('item-events.jsonl').splitlines()]
    for kind in ['fork', 'delivery']:
        require(Counter(e['item'] for e in events if e['kind'] == kind) == Counter(planned), kind)
    join = json.loads(read('join.json'))
    require(join['status'] == 'joined' and join['wave'] == w['wave'], 'Join')
    receipts = [t for t in tools if t['name']=='sp_join' and t.get('status')=='joined'
                and t.get('wave')==w['wave'] and t['ok']]
    require(len(receipts)==1, 'Join receipt count')
    published = receipts[0]['publication']
    require(published == {f['path']:digest(f['text'].encode()) for f in join['artifacts']}, 'Published hash')
    require(set(published) == {p for o in orders for p in o['writes']}, 'Write scopes')
    unchanged = sum(digest(f['text'].encode()) == files[f['path']] for f in join['artifacts'])
    runs = [c for c in calls if c.get('wave') == w['unitDir']]
    require({c['item'] for c in runs} == planned, 'Request mapping')
    ts = sorted({at for c in runs for at in (c['t'], c['end'])})
    overlap = peak = 0
    for start, end in zip(ts, ts[1:]):
        width = len({r['item'] for r in runs if r['t'] <= start and r['end'] >= end})
        peak = max(peak, width)
        if width >= 2:
            overlap += end - start
    require(peak == w['peak'] and overlap == round(1000*w['overlapSec']), 'Overlap')
    print(f'Wave {idx}: {len(planned)} items, {overlap/1000:.3f}s overlap, {unchanged}/{len(published)} unchanged')
    return overlap, len(published), unchanged


def verify_arm(root, row, task):
    name = row['arm']
    with ZipFile(root / (name+'.zip')) as z:
        require(z.testzip() is None, 'ZIP CRC')
        entries = verify_manifest(z.read('SHA256SUMS'), z.read)
        require(len(entries)+1 == len(z.namelist()) and entries == set(z.namelist())-{'SHA256SUMS'}, 'Archive entries')
        load = lambda n: json.loads(z.read(n+'.json'))
        r, calls, tools = load('report'), load('streams'), load('tool-timeline')
        grade, frozen = load('grade/score'), load('frozen')
        ev = [json.loads(line) for line in z.read('session.jsonl').splitlines()]
        require([e['seq'] for e in ev[1:]] == list(range(len(ev)-1)), 'Event sequence')
        require(ev[-1]['type'] == 'turn/end' and r['end'] == 'completed', 'Turn')
        ids = Counter(e['data']['callId'] for e in ev if e['type']=='tool/call')
        results = Counter(e['data']['message']['toolCallId'] for e in ev if e['type']=='tool/result')
        require(ids == results == Counter(t['id'] for t in tools), 'Tool receipts')
        require(len(calls)==int(row['requests']) and len(calls)==len(r['calls']), 'Calls')
        provider = 'deepseek-official' if name=='B-on' else 'deepseek-account'
        require(r['route']==row['route'] and r['arm']==name.split('-')[1], 'Route')
        require(all((c['model'],c['provider'],c['effort'],c['reasoningChunks']) ==
                    ('deepseek-v4-pro',provider,'off',0) for c in calls), 'Model and effort')
        require(bool(r['pluginTools']) == (name=='B-on'), 'Plugin state')
        known = [c for c in calls if 'output' in c]
        require(len(known)==int(row['known']), 'Known usage')
        hit, miss, output = [sum(c[key] for c in known) for key in ('cacheRead','input','output')]
        require(hit+miss==int(row['input_tokens']) and output==int(row['output_tokens']), 'Tokens')
        require(abs((hit*.15+miss*4.5+output*13.5)/1e6-float(row['known_cost_cny']))<1e-8, 'Cost')
        require(max(c['end'] for c in calls)-calls[0]['t']==round(1000*float(row['e2e_s'])), 'E2E')
        require(grade['task']==row['task']==task and grade['integrity_ok'] and not frozen['protectedChanges'], 'Integrity')
        for k, v in [('api_passed','core_transform_cases_passed'),('api_total','core_transform_cases_total'),
                     ('public_pass','public_pass'),('strict_pass','strict_pass'),('verifiers_passed','passed_verifiers')]:
            require(int(row[k])==grade[v], v)
        for path, sha in frozen['sha256'].items():
            require(sha==digest(z.read('submission/'+path)), path)
        print(f"{name}: {len(ev)} events, {len(calls)} requests, {len(tools)} tool calls, {len(known)} usage records")
        if name=='B-on':
            waves = load('wave-evidence')['waves']
            require(len(waves)==int(row['waves'])==int(row['joins']), 'Wave count')
            require(load('package-manifest')['version']==row['plugin']=='0.2.9','Plugin version')
            wire = [json.loads(line) for line in z.read('provider-usage.jsonl').splitlines()]
            require(all(e['thinking']=='disabled' and e['returned']==load('rate')['id']
                        and e['http']==200 and e['complete'] for e in wire), 'Ofox route')
            host = Counter((c['input'],c['output'],c['cacheRead']) for c in known)
            net = Counter((e['usage']['input_tokens'],e['usage']['output_tokens'],
                           e['usage']['cache_read_input_tokens']) for e in wire)
            require(not host-net and len(wire)==len(known)+1,'Ofox usage reconciliation')
            stats = [verify_wave(z,i,w,calls,tools,frozen['sha256']) for i,w in enumerate(waves,1)]
            require([sum(col) for col in zip(*stats)]==[
                round(1000*float(row['overlap_s'])),int(row['published']),int(row['unchanged'])], 'Wave totals')
            require(sum(len(w['branches']) for w in waves)==int(row['items']),'Item count')
        require(grade['strict_pass']==(name=='B-on'), 'Strict gain')
        require(grade['total_verifiers']==int(row['verifiers_total']), 'Check count')
        requests = [e for e in rows(root,'requests.csv') if e['arm']==name]
        timeline = [e for e in rows(root,'tools.csv') if e['arm']==name]
        require(len(requests)==len(calls) and len(timeline)==len(tools), 'Timeline lengths')
        for x,c in zip(requests,calls):
            require(x['role']==c['role'] and x['item']==c.get('item','') and
                    round(1000*float(x['duration_s']))==c['end']-c['t'], 'Request timeline')
        for x,t in zip(timeline,tools):
            require(x['tool']==t['name'] and round(1000*float(x['start_s']))==t['t']-calls[0]['t'],
                    'Tool timeline')
        return load('initial'), r['prompt'], frozen['image'], grade['scoring_revision'], sorted(c['id'] for c in grade['checks'])


if __name__ == '__main__':
    for task in ('C031','C049'):
        directory = root / task
        names = verify_manifest((directory/'SHA256SUMS').read_bytes(),lambda n:(directory/n).read_bytes())
        require(names=={'A-off.zip','B-on.zip','comparison.csv','requests.csv','tools.csv'}, 'Manifest')
        a,b = rows(directory,'comparison.csv')
        require([a['arm'],b['arm']]==['A-off','B-on'],'Arm order')
        require(verify_arm(directory,a,task)==verify_arm(directory,b,task),
                'Paired starter, prompt and grade definition')
        print(task, 'A/B verified')
