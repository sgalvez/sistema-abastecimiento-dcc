"""Simulación académica reproducible sobre la Tarea 3 V3 aprobada."""
import csv, json, zipfile
from datetime import date, timedelta
from pathlib import Path
ROOT=Path(__file__).resolve().parent
plan=json.loads((ROOT.parent/'plan_t3_v3.json').read_text())
s=plan['increments'][0]
cards=[a for a in plan['activities'] if a['increment']==1]
start,end=map(date.fromisoformat,(s['start'],s['end']))
days=[start+timedelta(days=i) for i in range((end-start).days+1)]
cal=plan['calendar']
hours=lambda d: 0 if d.weekday()>4 or str(d) in cal['holidays'] else cal['half_day_hours'] if str(d) in cal['half_days'] else cal['daily_hours']
window=sum(map(hours,days)); total=sum(a['effort_hh'] for a in cards)
cost=sum(a['cost_clp'] for a in cards); pf=sum(a['functional_pf'] for a in cards)
assert window==88 and pf==22 and len(cards)==4
rows=[]; elapsed=0
for i,d in enumerate([start]+days):
 if i: elapsed+=hours(d)
 remaining=total*(1-elapsed/window)
 rows.append(dict(fecha=str(d),corte='Inicio' if not i else 'Cierre del día',laborable=bool(hours(d)),hh_pendientes_plan=remaining,hh_pendientes_simuladas=remaining,pf_pendientes_ideal=pf*(1-elapsed/window),pf_pendientes_simulados=0 if i and d==end else pf,pf_aceptados_acumulados=pf if i and d==end else 0))
model=dict(escenario='Simulación sin incidencias',plan_version=plan['plan_version'],inicio=str(start),fin=str(end),dias_laborables=sum(hours(d)>0 for d in days),horas_hombre=total,costo_clp=cost,pf_funcionales=pf,pf_ajustados=sum(a['adjusted_pf'] for a in cards),capacidad_equipo_hh=window*plan['team_size'],aceptacion_simulada=str(end),issues=[a['issue_number'] for a in cards],velocidad_pf_por_sprint=pf,velocidad_pf_por_hl_ventana=pf/window,supuesto='Esfuerzo uniforme por hora laborable; aceptación completa al cierre. Datos ficticios, sin pruebas reales.',cortes=rows)
with (ROOT/'burndown_sprint_1.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(ROOT/'sprint_1.json').write_text(json.dumps(model,ensure_ascii=False,indent=2)+'\n')
def svg(field,title,maxval):
 pts=' '.join(f'{80+i*750/(len(rows)-1):.1f},{310-r[field]*220/maxval:.1f}' for i,r in enumerate(rows))
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 400" role="img" aria-label="{title}"><rect width="940" height="400" fill="white"/><g font-family="Arial" fill="#17313b"><text x="60" y="35" font-size="22">{title}</text><text x="60" y="62" font-size="16">Simulación sin incidencias · S1 · 07–22 diciembre 2026</text><path d="M80 85V310H840" fill="none" stroke="#999"/><text x="15" y="95">{maxval:.2f}</text><text x="50" y="315">0</text><polyline points="{pts}" fill="none" stroke="#087c72" stroke-width="3"/><text x="80" y="340">07/12 inicio</text><text x="745" y="340">22/12 cierre</text><text x="80" y="375">No hay trabajo los fines de semana ni el 8/12. Aceptación al cierre.</text></g></svg>'
(ROOT/'burndown_sprint_1.svg').write_text(svg('hh_pendientes_simuladas','Horas-hombre pendientes',total))
(ROOT/'burndown_pf_sprint_1.svg').write_text(svg('pf_pendientes_simulados','PF funcionales pendientes',pf))
(ROOT/'cierre_sprint_1.md').write_text(f'''# Cierre simulado del sprint 1

Base: Tarea 3 V3, ADR-T3-001. Sustituye la simulación anterior de 17 PF al 21/12.

| Dato | Resultado |
|---|---:|
| Ventana | 07/12/2026 a 22/12/2026 |
| Actividades aceptadas | 4 de 4: navegación, roles, catálogo y solicitud |
| PF funcionales aceptados | 22 |
| Esfuerzo | {total:.2f} horas-hombre |
| Capacidad disponible | 440 horas-hombre |
| Costo | $6.874.560 CLP |
| Desviación | 0% |
| Velocidad | 22 PF funcionales/sprint |

![Burndown de esfuerzo](burndown_sprint_1.svg)

![Burndown de alcance](burndown_pf_sprint_1.svg)

El esfuerzo se reparte uniformemente entre once días hábiles ({total/11:.2f} horas-hombre/día). El alcance solo se descuenta cuando se acepta: al cierre del 22/12. La línea ideal de PF es una referencia, no aceptación parcial. Las fechas son académicas y no las marcas automáticas de GitHub. No se acredita software implementado.

La velocidad de 22 PF por sprint describe este único cierre. No permite afirmar una velocidad estable para el equipo. Su equivalente de ventana es 0,25 PF funcionales/HL, distinto de los 0,33 PF ajustados/HL históricos usados para estimar. Los sprints futuros todavía no tienen velocidad observada.

El 24% de calidad ya está incluido. El 80% de productividad se mantiene como observación, sin descontarlo otra vez. El escenario con incidencias de Tarea 4 se conserva separado.
''')
with zipfile.ZipFile(ROOT/'CC73J_Sprint_1_simulacion_sin_incidencias.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in ROOT.iterdir():
  if p.suffix in ('.json','.csv','.svg','.md') or p.name=='generar_v3.py':z.write(p,p.name)
print(json.dumps({k:v for k,v in model.items() if k!='cortes'},ensure_ascii=False))
