"""Check the project and trace dependencies. Python 3.9+, standard library only."""
import argparse, csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TABLES = 'spec topics learning resources scope coverage answers work'.split()
ID = dict(zip(TABLES[:4]+['work'], 'STKRW'))

def read(root):
    data = {}
    for key in TABLES:
        path = root / ('project' if key == 'work' else 'map') / (key+'.csv')
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rows = list(csv.DictReader(stream))
        for row in rows:
            if None in row or None in row.values():
                raise ValueError('Malformed CSV in '+key)
        data[key] = rows
    return data

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def check(d, strict=False):
    ids = {}
    for name, prefix in ID.items():
        ids[name] = {r['id'] for r in d[name]}
        require(len(ids[name]) == len(d[name]), 'Duplicate ID in '+name)
        for key in ids[name]:
            require(re.fullmatch(prefix+r'\d{4}',key), 'Invalid ID '+key)
    for table, fields in [('scope',dict(spec='spec',topic='topics',learning='learning')),
                          ('coverage',dict(resource='resources',learning='learning')),
                          ('answers',dict(resource='resources',answer='resources'))]:
        seen = set()
        for row in d[table]:
            require(all(row.values()), 'Missing link detail '+str(row))
            link = tuple(row.values())
            require(link not in seen, 'Duplicate '+str(row))
            seen.add(link)
            for field,name in fields.items():
                require(row[field] in ids[name], 'Unknown '+field+' in '+str(row))
    for item in d['work']:
        require(item['state'] in ['parked','open','working','closed'],item['id'])
        for key in filter(None,item['related_ids'].split('|')):
            require(key in set.union(*ids.values()) or re.fullmatch(r'P\d+\.\d+(-T\d{4})?',key),key)
    resources = {r['id']:r for r in d['resources']}
    for key,r in resources.items():
        p,c = r['production'],r['classroom']
        require(p in ['planned','draft','provisional','revision-required','retired'],key+' production')
        require(c in ['untried','tried','approved','revisit'],key+' classroom')
        require(r['needs_answer'] in ['yes','no'],key+' answer flag')
        if c!='untried':
            require(r['classroom_evidence'].strip(),key+' classroom evidence missing')
        if p=='provisional':
            require(all(r[x].strip() for x in ['title','kind','source','release','revision','qa_evidence']),key+' release details')
            require(any(a['resource']==key for a in d['coverage']),key+' unmapped')
            if r['needs_answer']=='yes':
                links=[a for a in d['answers'] if a['resource']==key]
                require(links and all(resources[a['answer']]['production']=='provisional' for a in links),key+' key missing or unfinished')
    if strict:
        for name,field in [('spec','spec'),('learning','learning'),('topics','topic')]:
            require(ids[name] and ids[name]=={a[field] for a in d['scope']},name+' scope incomplete')
            require(all(all(r.values()) for r in d[name]),name+' incomplete fields')
        active = {k for k,r in resources.items() if r['production']!='retired'}
        require(active and all(resources[k]['production']=='provisional' for k in active),'unfinished releases')
        for key in ids['learning']:
            roles={a['role'] for a in d['coverage'] if a['learning']==key and a['resource'] in active}
            require({'teaches','practises','assesses'}<=roles,key+' incomplete teaching, practice or assessment')

def impact(d,key):
    ks = {a['learning'] for a in d['scope'] if key in a.values()}
    ks.update(a['learning'] for a in d['coverage'] if key in (a['resource'],a['learning']))
    rs = {a['resource'] for a in d['coverage'] if a['learning'] in ks}
    if key.startswith('R'):
        rs.add(key)
    direct = rs.copy()
    for a in d['answers']:
        if direct.intersection([a['resource'],a['answer']]):
            rs.update([a['resource'],a['answer']])
    return ks,rs

def metrics(d):
    active = [r for r in d['resources'] if r['production']!='retired']
    return len(active),sum(r['production']=='provisional' for r in active),sum(r['classroom']=='approved' for r in active)

def navigation(root):
    for f in root.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if '://' not in link and not link.startswith('#'):
                require((f.parent/link.split('#')[0]).exists(),str(f)+' broken '+link)
    status=(root/'STATUS.md').read_text(encoding='utf8')
    road=(root/'ROADMAP.md').read_text(encoding='utf8')
    task=re.search(r'Next task (P\d+\.\d+)',status)
    if task:
        require('- [ ] '+task[1]+' ·' in road,'Next task not open')
    for f in ['AGENTS.md','STATUS.md','ROADMAP.md','project/brief.md','decisions/README.md']:
        require((root/f).stat().st_size>100,f)

def test():
    d={k:[] for k in TABLES}
    for i,table in enumerate(['spec','topics','learning']):
        d[table]=[dict(id=prefix+number) for prefix in ['STK'[i]] for number in ['0001','0002']]
    d['scope']=[dict(spec='S0001',topic='T0001',learning='K0001'),dict(spec='S0002',topic='T0002',learning='K0002')]
    for i,kind in enumerate(['slides','worksheet','extension','mixed','answers','unrelated'],1):
        key=f'R{i:04d}'
        d['resources'].append(dict(id=key,title=kind,kind=kind,revision='1',source='fixture',release='fixture',
            needs_answer='yes' if i in (2,3,4) else 'no',production='provisional',classroom='untried',
            qa_evidence='checked',classroom_evidence=''))
        d['coverage'].append(dict(resource=key,learning='K0002' if i==6 else 'K0001',location='1',role=kind))
        if i in (2,3,4):
            d['answers'].append(dict(resource=key,question='1',answer='R0005',location=str(i)))
    d['coverage'].append(dict(resource='R0004',learning='K0002',location='2',role='assesses'))
    check(d)
    require(impact(d,'K0001')[1]=={f'R{i:04d}' for i in range(1,6)},'impact')
    require(impact(d,'R0004')[0]=={'K0001','K0002'},'reverse')
    require(metrics(d)==(6,6,0),'initial progress')
    sheet=d['resources'][1]
    sheet.update(classroom='approved',classroom_evidence='teacher confirmed v1')
    check(d)
    require(metrics(d)==(6,6,1),'approval')
    d['work'].append(dict(id='W0001',state='open',related_ids='R0002|K0001'))
    sheet.update(production='revision-required',classroom='revisit')
    check(d)
    require(metrics(d)==(6,5,0),'revision')
    sheet.update(production='provisional',revision='2',qa_evidence='v2 checked')
    d['work'][0]['state']='closed'
    check(d)
    require(metrics(d)==(6,6,0),'release after feedback')
    d['coverage'][0]['learning']='K9999'
    try:
        check(d)
    except ValueError as e:
        require('Unknown learning' in str(e),'wrong error')
    else:
        raise ValueError('broken link accepted')
    print('PASS impact, reverse lookup, separate approval, feedback, re-release, broken link rejection')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('id',nargs='?')
    parser.add_argument('--test',action='store_true')
    parser.add_argument('--strict',action='store_true')
    args=parser.parse_args()
    data=read(ROOT)
    navigation(ROOT)
    check(data,args.strict)
    n,p,c=metrics(data)
    print('PASS navigation and registers')
    print(f'Production {p}/{n} ({p/n:.1%}) | Approval {c}/{n} ({c/n:.1%})' if n else 'Production and approval not yet scoped')
    if args.id:
        require(any(r['id']==args.id for t in TABLES[:4] for r in data[t]),'Unknown ID')
        ks,rs=impact(data,args.id)
        for table in ['scope','learning','resources','coverage','answers']:
            for r in data[table]:
                if (r.get('id') in ks|rs or r.get('learning') in ks or
                    (table=='answers' and r['resource'] in rs)):
                    print(table,*r.values(),sep=' | ')
    if args.test:
        test()
