import json,re,sys
known={238222:'jei',890405:'gregtechceu-modern',238086:'kubejs',328085:'create',289412:'ftb-quests-forge',419699:'architectury-api',348521:'cloth-config',309927:'curios',306770:'patchouli',367706:'fancymenu',233019:'ai-improvements',422301:'sophisticated-backpacks',268560:'mekanism',32274:'journeymap',223852:'storage-drawers'}
out={}
for p in sys.argv[1:]:
    m=json.load(open(f'{p}/x/manifest.json'))
    html=open(f'{p}/x/modlist.html',encoding='utf-8').read()
    items=re.findall(r'<li><a href=(\S+?)>(.*?)</a></li>',html)
    print(p,len(m['files']),len(items))
    rows=[]
    for f,(url,name) in zip(m['files'],items):
        url=url.strip('"');slug=url.rstrip('/').split('/')[-1]
        if f['projectID'] in known: print('  check',f['projectID'],known[f['projectID']],'->',slug)
        rows.append(dict(pid=f['projectID'],fid=f['fileID'],req=f.get('required',True),slug=slug,name=name,cat=url.split('/')[-2]))
    out[p]=rows
json.dump(out,open('/home/claude/work/mods.json','w'),indent=1)
