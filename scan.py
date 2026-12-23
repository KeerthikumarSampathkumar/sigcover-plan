import json,glob,csv,re
CW={"CWE-345","CWE-347","CWE-354"}
KW=["not covered","not included in the signature","does not cover","not signed","unsigned","not part of the signed","outside the signature","without a delimiter","ambiguous","concatenat","signed element","wrapping","not authenticated by","not protected by the signature"]
n=0;rows=[]
for p in glob.glob('adb/advisories/github-reviewed/*/*/*/*.json'):
    d=json.load(open(p))
    if not CW & set(d.get('database_specific',{}).get('cwe_ids',[])): continue
    n+=1
    t=(d.get('summary','')+' '+d.get('details','')).lower()
    hits=[k for k in KW if k in t]
    if hits:
        fix=[r['url'] for r in d.get('references',[]) if '/commit/' in r['url'] or '/pull/' in r['url']]
        pk=d.get('affected',[{}])[0].get('package',{}).get('name','')
        rows.append([d['id'],d['published'][:10],pk,d.get('summary',''),';'.join(hits),';'.join(fix[:2])])
rows.sort(key=lambda r:r[1])
w=csv.writer(open('SCREENING_B2.csv','w',newline=''));w.writerow(["id","published","package","summary","keywords","fix_links"]);w.writerows(rows)
print("cwe-matching:",n,"keyword-passing:",len(rows))
