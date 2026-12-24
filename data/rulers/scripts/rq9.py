from rq import *
for c,ls in (('rome','wd:Q220'),('carthage','wd:Q6343'),('mexico','wd:Q13695 wd:Q1489')):
    q('evx_'+c,'SELECT DISTINCT ?i ?en ?t ?tp ?n WHERE {VALUES ?l {%s} ?i wdt:P276 ?l. ?i p:P585/psv:P585 ?tv. ?tv wikibase:timeValue ?t; wikibase:timePrecision ?tp. ?i wikibase:sitelinks ?n. FILTER(?n>9) FILTER(?t < "1901-01-01T00:00:00Z"^^xsd:dateTime) ?i rdfs:label ?en. FILTER(lang(?en)="en")} ORDER BY ?t'%ls,40)
