export function validateScenario(value, plan){
 if(!value||value.schema_version!==1||value.plan_version!==plan.plan_version||!Array.isArray(value.incidents)||value.incidents.length>3)throw Error('El archivo no corresponde a esta planificación.');
 const valid=new Set(plan.activities.filter(a=>a.increment===1&&a.non_trivial).map(a=>a.issue_number)),seen=new Set();
 return {schema_version:1,plan_version:plan.plan_version,incidents:value.incidents.map(i=>{
  if(!valid.has(i.issue_number)||seen.has(i.issue_number)||!['none','cost25','extra','effort40'].includes(i.kind))throw Error('Incidencia o actividad no válida.');
  seen.add(i.issue_number);const hh=Number(i.extra_hh??0);if(!Number.isFinite(hh)||hh<0||hh>160)throw Error('El apoyo debe estar entre 0 y 160 HH.');
  if(i.kind==='extra'&&hh<=0)throw Error('Indica las horas de la persona adicional.');
  return {issue_number:i.issue_number,kind:i.kind,extra_hh:i.kind==='extra'?hh:0};
 })};
}
export function calculate(plan, incidents=[]){
 const activities=plan.activities.map(a=>{const i=incidents.find(i=>i.issue_number===a.issue_number),factor=i?.kind==='effort40'?.6:1,extra=i?.kind==='extra'?i.extra_hh:0;return {...a,actual_hh:a.effort_hh*factor+extra,actual_cost:a.cost_clp*factor*(i?.kind==='cost25'?1.25:1)+extra*(a.cost_clp/a.effort_hh),extra_hh:extra,incident:i?.kind||'none'};});
 const sum=(xs,k)=>xs.reduce((t,a)=>t+a[k],0),s1=activities.filter(a=>a.increment===1);
 return {activities,cost:sum(activities,'actual_cost'),hh:sum(activities,'actual_hh'),s1cost:sum(s1,'actual_cost'),s1hh:sum(s1,'actual_hh'),extra:sum(s1,'extra_hh'),baseTeamS1:sum(s1,'actual_hh')-sum(s1,'extra_hh')};
}
