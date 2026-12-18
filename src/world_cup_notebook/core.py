"""World Cup Notebook core: edition maths for a personal notebook."""
EDITIONS=[{"year":2006,"champion":"Italy","runner_up":"France","goals":147,"matches":64,"teams":32},
{"year":2010,"champion":"Spain","runner_up":"Netherlands","goals":145,"matches":64,"teams":32},
{"year":2014,"champion":"Germany","runner_up":"Argentina","goals":171,"matches":64,"teams":32},
{"year":2018,"champion":"France","runner_up":"Croatia","goals":169,"matches":64,"teams":32},
{"year":2022,"champion":"Argentina","runner_up":"France","goals":172,"matches":64,"teams":32}]
def compute(v):
    year,goals,matches,teams=(float(v[k]) for k in ("year","goals","matches","teams"))
    if not 1930<=year<=2026: raise ValueError("year must be 1930..2026")
    if goals<=0 or matches<=0 or teams<2: raise ValueError("goals/matches must be > 0 and teams >= 2")
    return {"goals_per_match":round(goals/matches,2),"goals_per_team":round(goals/teams,2),
            "matches_per_team":round(2*matches/teams,2),"minutes_per_goal":round(90*matches/goals,1),
            "years_since":int(2026-year)}
def demo_input(): return {"year":2022,"goals":172,"matches":64,"teams":32}
def titles(editions=EDITIONS):
    out={}
    for e in editions: out[e["champion"]]=out.get(e["champion"],0)+1
    return out

CHART=[('2006', 147), ('2010', 145), ('2014', 171), ('2018', 169), ('2022', 172)]
CHART_TITLE='Goals by edition (demo notebook)'
PALETTE="#fb923c"
def _fmt(v):
    return str(int(v)) if float(v)==int(v) else ("%g"%v)
def grafico_svg():
    vals=CHART; mx=max(v for _,v in vals); W,H,base,bw=760,420,340,88
    gap=(W-120-len(vals)*bw)/(len(vals)-1 if len(vals)>1 else 1); bars=""
    for i,(lab,v) in enumerate(vals):
        h=250*v/mx; x=60+i*(bw+gap); y=base-h
        bars+=(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw}" height="{h:.1f}" rx="10" fill="{PALETTE}" opacity="{0.55+0.09*i:.2f}"/>'
               f'<text x="{x+bw/2:.1f}" y="{y-10:.1f}" fill="#f8fafc" font-size="17" font-weight="700" text-anchor="middle">{_fmt(v)}</text>'
               f'<text x="{x+bw/2:.1f}" y="{base+28}" fill="#cbd5e1" font-size="15" text-anchor="middle">{lab}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" rx="24" fill="#0a0f14"/>'
            f'<text x="60" y="52" fill="#f8fafc" font-size="24" font-weight="800">{CHART_TITLE}</text>'
            f'<line x1="50" y1="{base}" x2="{W-40}" y2="{base}" stroke="#475569" stroke-width="2"/>{bars}</svg>\n')
