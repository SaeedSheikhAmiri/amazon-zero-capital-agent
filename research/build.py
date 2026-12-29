from pathlib import Path
import math,json,collections
root=Path(__file__).parent
d=json.loads((root/'data/inputs.json').read_text())
rows="""reactivate|DTC partner reactivation|Paid pilot then monthly fee|1–4|7–20|high|Access and renewal → use prior sellers and holdout|$1k recruitment, $2k maintenance, vendor cases|21 25 26|4
agency_desk|White-label partner desk|Agency pays per brand|1–4|6–20|high|Resale margin → minimum batch and scope|White-label precedent, rate unknown|18 21|3.5
sponsor|Newsletter sponsorship sales|Share of collected ad spend|1–6|8–20|medium|Unsold inventory → secure mandates and bundle renewals|25% marketplace example|29|3.5
dtc|Full DTC affiliate management|Monthly management|2–6|12–30|medium|Daily operations → require brand support|Maintenance and content case|21 27|3
cc|Creator Connections only|Brand retainer|1–6|6–20|high|Cheap setup → sell verified activation|$750 entry and self-service|7 17 19 20 43|3
implementation|Automation implementation referrals|Partner share on software or project|2–6|5–20|medium|Attribution → register opportunity first|Zapier partner program|33|3
saas|SaaS affiliate publishing|Recurring subscription share|3–12|8–20|high|No buyers → partner demos with existing publishers|HubSpot headline 30%|31|2.5
shopify|Merchant upgrade introductions|Qualified one-time payouts|2–9|5–18|medium|Eligibility → prequalify with implementation firm|Conditional $2,500 example|34|2.5
rep|Wholesale sales rep|Percentage on paid invoices|2–9|10–25|medium|Reorders and terms → protected accounts|Historical rep economics|30|2.5
events|B2B appointment setting|Fee per held qualified call|1–3|10–25|high|Disputes → written acceptance rules|Hourly substitute $10–20|22 32|2.5
talent|Creator talent sales|Negotiated brand deal share|1–6|10–25|medium|Creator trust → limited nonexclusive trial|Platform alternative, fee unknown|20 29|2.5
hybrid|Espresso site plus CC service|Affiliate income and fee|2–8|18–35|medium|Split time and conflicts → sequence and disclose|Separate economics only|14 17 35|2
ugc|UGC matching|Fixed sourcing fee|1–4|8–25|medium|Revisions → preagree rights and brief|Low marketplace cost|20|2
content|Offsite Associates plus CC|Shipped commissions|4–15|10–20|high|No audience → borrow distribution with permission|Search and bonus risk|1 14 37 38 40|2
ma|FBA or site sale introductions|Contracted share of broker fee|4–18|8–25|low|Legal scope and lumpiness → cleared broker relationship|15% broker tier, no introducer quote|13 28|1.5
onsite|Onsite shopping videos|Attributed onsite income|3–12|10–20|low|Product access → owned products only|Kitchen 1.25%|6 40|1.5"""
routes=[]
for row in rows.splitlines():
 i,n,h,f,t,a,b,e,s,v=row.split('|')
 routes.append(dict(id=i,name=n,how_it_earns=h,capital_usd=0,first_income_months=f,time_to_8k_week_months='insufficient data',owner_hours_per_week=t,automation=a,bottleneck=b,evidence=e,sources=['S'+x for x in s.split()],confidence='low',score_1_to_5=float(v)))
def probability(rate,churn,goal):
 # Poisson arrivals. Absorb paths once three consecutive months reach goal.
 dist={(0,0):1.}
 for m in range(3,19):
  new=collections.defaultdict(float)
  for (n,run),w in dist.items():
   for keep in range(n+1):
    p=math.comb(n,keep)*(1-churn)**keep*churn**(n-keep)
    for add in range(20):
     k=min(8,keep+add)
     streak=run+1 if k>=goal else 0
     if streak<3:new[k,streak]+=w*p*math.exp(-rate)*rate**add/math.factorial(add)
  dist=new
 return max(0,100*(1-sum(dist.values())))
sims=[dict(wins_per_month=r,churn_pct=c*100,four_pct=round(probability(r,c,4),6),eight_pct=round(probability(r,c,8),6)) for r,c in [(.09,.05),(.25,.05),(.5,.05),(.5,.1),(1,.05)]]
print(sims)
uncertainties=[
'No representative solo-operator close, renewal, churn, capacity or income cohort. No owner network assumed.',
'No ASIN-level order averages, paid bonus coverage, SKU classification or traffic history. Prices are illustrative.',
'No observed willingness to pay $4,500 per month for a narrowly scoped service. No measured incremental margin.',
'Zero cash requires existing lawful communication channels and the client paying every external cost.']
rec=dict(route_id='reactivate',name=routes[0]['name'],why='Start from prior sales in a client-owned program. Test incremental contribution before expanding.',time_to_8k_week_months=None,probability_pct=None,conditional_months=[12,18],conditional_probability_pct=[0.00041,0.377679])
obj=dict(recommended=rec,routes=routes,niches=d['niches'],uncertainties=uncertainties,sources=d['sources'],method=dict(as_of='2026-12-29',date_basis='Access date unless noted in claim',source_keys='IDs in sources',target_monthly_usd=8000*52/12,avg_order_usd='rounded single price proxy only',cc_bonus_median_pct='mapped category, not product',ctr=.05,conversion=.07,stress_conversion=.02,conditional_months='Eight premium accounts, illustrative fast path only',conditional_probability_pct='By M18 with 0.09 to 0.25 monthly wins, 5% churn, $4500 fee, 8 seats and zero costs',simulations=sims))
blob=json.dumps(obj,ensure_ascii=False,indent=2)
(root/'data/brokerage-review.json').write_text(blob+'\n')
(root/'data/search-log.txt').write_text('\n'.join(d['queries'])+'\n')
def refs(ids):return ', '.join(f'[{x}](#src-{x})' for x in ids)
def table(headers,rows):
 def line(row):return '| '+' | '.join(map(str,row))+' |'
 return '\n'.join([line(headers),line(['---']*len(headers))]+[line(row) for row in rows])
rt=table(['Route','Earnings','Cash','First $ mo','Goal mo','Hours/wk','AI','Obstacle → action','Evidence','Source','/5'],[[r['name'],r['how_it_earns'],'$0',r['first_income_months'],'ID',r['owner_hours_per_week'],r['automation'],r['bottleneck'],r['evidence'],refs(r['sources']),r['score_1_to_5']] for r in routes])
nt=table(['Niche','Base assumption','CC','Order proxy','Full $/sale','Clicks','Views full','Views ¼','Views base','Confidence','Price','/5'],[[n['name'],n['amazon_category']+' '+str(n['base_rate_pct'])+'%',str(n['cc_bonus_median_pct'])+'%',f"${n['avg_order_usd']:,}",f"{n['commission_per_sale_cc_usd']:.2f}",*[f"{n[k]:,}" for k in ['clicks_needed_cc','pageviews_needed_8k_week_cc','pageviews_quarter_coverage','pageviews_base_only']],n['confidence'],refs(n['sources'][-1:]),n['score_1_to_5']] for n in d['niches']])
st=table(['Retainers won/mo','Monthly churn','4 × $2k','8 × $4.5k'],[[s['wins_per_month'],str(round(s['churn_pct']))+'%',*[f"{s[k]:.5g}%" for k in ('four_pct','eight_pct')]] for s in sims])
sources=table(['ID','Source','Checked','Evidence class','What it supports'],[[f"""<a id="src-{s['id']}"></a>{s['id']}""",f"""[{s['name']}]({s['url']})""",s['date'],s['confidence'],s['claim']] for s in d['sources']])
report=(root/'analysis.md').read_text()
for key,val in [('ROUTES',rt),('NICHES',nt),('SCENARIOS',st),('SOURCES',sources),('JSON',blob)]:report=report.replace('@@'+key,val)
(root/'brokerage-review.md').write_text(report)
try:import markdown
except ImportError:quit()
html=markdown.markdown(report,extensions=['tables','fenced_code']).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
(root/'brokerage-review.html').write_text("""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>US brokerage feasibility · December 2026</title><style>
body{max-width:1320px;margin:4% auto;padding:0 4%;font:17px/1.6 system-ui;color:#172e35;background:#fdfcf8}p,ol,ul{max-width:85ch}h2{border-top:3px solid #197562;padding-top:1em;margin-top:2em;font: bold 2em/1.18 Georgia}h2:first-child{margin-top:0}h3,a,strong{color:#075e55}.scroll,pre{overflow:auto}table{border-collapse:collapse;font:14px/1.45 system-ui;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:10px;border-bottom:1px solid #cddbd6;vertical-align:top}th{background:#15453f;color:white}tr:nth-child(even),pre{background:#edf4ef}pre{padding:1em;font-size:13px}tr:hover{background:#fcecc9}li{margin-bottom:.4em}</style>"""+html+'</html>')
