import subprocess,time,os,sys,csv
def q(name,query,tmo=75):
    f=f'wdq/{name}.csv'
    if os.path.exists(f) and os.path.getsize(f)>60 and 'imeout' not in open(f,errors='replace').read()[-300:]: return f
    r=subprocess.run(['curl','-s','-m',str(tmo),'-o',f,'-w','%{http_code} %{size_download}','-G','https://query.wikidata.org/sparql','--data-urlencode','query='+query,'-H','Accept: text/csv','-A','time-map/1.0'],capture_output=True,text=True)
    print(name,r.stdout,'TIMEOUT' if os.path.exists(f) and 'imeout' in open(f,errors='replace').read()[-300:] else '',flush=True);time.sleep(4);return f
HOLD='SELECT ?p ?pen ?h ?hen ?s ?e ?sp ?ep ?rank WHERE {VALUES ?p {%s} ?h p:P39 ?x. ?x ps:P39 ?p; wikibase:rank ?rank. ?x pqv:P580 ?sv. ?sv wikibase:timeValue ?s; wikibase:timePrecision ?sp. OPTIONAL{?x pqv:P582 ?ev. ?ev wikibase:timeValue ?e; wikibase:timePrecision ?ep} FILTER(?s < "1901-01-01T00:00:00Z"^^xsd:dateTime) ?p rdfs:label ?pen. FILTER(lang(?pen)="en") ?h rdfs:label ?hen. FILTER(lang(?hen)="en")}'
