(() => {
  'use strict';
  const {nodes,cases}=window.COORDINATE, byId=new Map(nodes.map(n=>[n.id,n])), children=new Map(nodes.map(n=>[n.id,[]]));
  nodes.forEach(n=>{if(n.parent)children.get(n.parent).push(n)});
  const tree=document.querySelector('#tree'),detail=document.querySelector('#detail'),search=document.querySelector('#search'),results=document.querySelector('#search-results'),inspector=document.querySelector('#inspector');
  const el=(name,cls,text)=>{const e=document.createElement(name);if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e};
  const buttons=new Map(), wrappers=new Map();let selected='core', currentCase=0;
  const pathOf=id=>{const path=[];let n=byId.get(id);while(n){path.unshift(n);n=n.parent?byId.get(n.parent):null}return path};
  function button(n,root=false){
    const b=el('button','node'+(root?' root-node':''));b.type='button';b.dataset.id=n.id;b.setAttribute('aria-pressed','false');b.setAttribute('aria-label',n.title+'，'+n.en);
    const marker=el('i','node-status'+(n.status==='draft'?' draft':''));marker.setAttribute('aria-hidden','true');
    const labels=el('span','titles');labels.append(el('strong','',n.title),el('small','',n.en));
    const arrow=el('span','node-arrow','›');arrow.setAttribute('aria-hidden','true');b.append(marker,labels,arrow);
    b.addEventListener('click',()=>select(n.id,{navigate:true,bring:matchMedia('(max-width:800px)').matches}));buttons.set(n.id,b);return b;
  }
  function branch(n,top=false){
    const wrap=el('div',top?'branch '+n.side:'child-wrap');wrappers.set(n.id,wrap);wrap.append(button(n));
    const sub=children.get(n.id);if(sub.length){const list=el('div','child-list');sub.forEach(child=>list.append(branch(child)));wrap.append(list)}return wrap;
  }
  tree.append(button(byId.get('core'),true),el('div','fork'));
  const branches=el('div','branches');children.get('core').forEach(n=>branches.append(branch(n,true)));tree.append(branches);
  function chips(ids,bring=false){
    const row=el('div','chips');[...new Set(ids)].forEach(id=>{
      const n=byId.get(id);if(!n)return;
      const b=el('button','chip',n.title);b.type='button';b.addEventListener('click',()=>{clearSearch();select(id,{navigate:true,bring:bring&&matchMedia('(max-width:800px)').matches});if(bring&&!matchMedia('(max-width:800px)').matches)document.querySelector('#map').scrollIntoView({block:'start'})});row.append(b)
    });return row;
  }
  function section(title,text){
    const s=el('section','detail-section');s.append(el('h3','',title),el('p','',text));return s;
  }
  function select(id,{navigate=false,bring=false}={}){
    if(!byId.has(id))id='core';selected=id;
    buttons.forEach((b,key)=>{b.classList.toggle('selected',key===id);b.setAttribute('aria-pressed',String(key===id))});
    const n=byId.get(id);detail.replaceChildren();
    const crumb=el('div','detail-breadcrumb',pathOf(id).map(x=>x.title).join(' / '));detail.append(crumb);
    const status=el('div','detail-status'+(n.status==='draft'?' is-draft':''));status.append(el('i','dot '+(n.status==='draft'?'proposed':'agreed')),document.createTextNode(n.status==='draft'?'待校准推论':'当前共识'));detail.append(status);
    detail.append(el('h2','detail-title',n.title),el('div','detail-en',n.en),el('p','detail-definition',n.definition));
    detail.append(section('为什么出现',n.why),section('现实中的例子',n.example));
    const qs=el('section','detail-section');qs.append(el('h3','','用它提出问题'));const ul=el('ul');n.questions.forEach(q=>ul.append(el('li','',q)));qs.append(ul);detail.append(qs);
    if(n.caveat)detail.append(el('div','detail-caveat',n.caveat));
    const related=el('section','detail-section');related.append(el('h3','','继续生长与关联'),chips([...children.get(id).map(c=>c.id),...n.links]));detail.append(related);
    const back=el('a','return-map','返回认知地图 ↑');back.href='#map';detail.append(back);
    inspector.scrollTop=0;
    if(navigate)history.replaceState(null,'','#node-'+id);
    if(bring)inspector.scrollIntoView({block:'start',behavior:'smooth'});
  }
  function applySearch(){
    const q=search.value.trim().toLowerCase();const matches=q?nodes.filter(n=>[n.title,n.en,n.definition,n.why,n.example,...n.questions].join(' ').toLowerCase().includes(q)):nodes;
    const visible=new Set(['core']);matches.forEach(n=>pathOf(n.id).forEach(a=>visible.add(a.id)));
    wrappers.forEach((w,id)=>{w.hidden=!visible.has(id)});
    const matchIds=new Set(matches.map(n=>n.id));
    buttons.forEach((b,id)=>b.classList.toggle('search-match',Boolean(q)&&matchIds.has(id)));
    results.hidden=!q;if(q)results.textContent=matches.length?'找到 '+matches.length+' 个匹配概念（保留其生长路径）。':'没有匹配概念，请尝试其他术语。';
  }
  function clearSearch(){search.value='';applySearch()}
  search.addEventListener('input',applySearch);
  document.querySelector('#reset-map').addEventListener('click',()=>{clearSearch();select('core',{navigate:true});search.focus()});
  const tabs=document.querySelector('#case-tabs'),panel=document.querySelector('#case-panel');
  const tabButtons=cases.map((c,i)=>{const b=el('button','case-tab',c.title);b.type='button';b.id='case-tab-'+i;b.setAttribute('role','tab');b.setAttribute('aria-controls','case-panel');b.addEventListener('click',()=>showCase(i));b.addEventListener('keydown',e=>{if(!['ArrowRight','ArrowLeft','Home','End'].includes(e.key))return;e.preventDefault();const next=e.key==='Home'?0:e.key==='End'?cases.length-1:(i+(e.key==='ArrowRight'?1:-1)+cases.length)%cases.length;showCase(next);tabButtons[next].focus()});tabs.append(b);return b});
  function showCase(i){
    currentCase=i;tabButtons.forEach((b,k)=>{b.setAttribute('aria-selected',String(k===currentCase));b.tabIndex=k===currentCase?0:-1});
    const c=cases[i];panel.setAttribute('aria-labelledby','case-tab-'+i);panel.replaceChildren(el('h3','',c.question));
    const split=el('div','case-split');[['personal','个人坐标',c.personal],['world','世界坐标',c.world]].forEach(([cls,title,body])=>{const side=el('div','case-side '+cls);side.append(el('h4','',title),el('p','',body));split.append(side)});
    const action=el('div','case-action');action.append(el('strong','','可采取的行动'),el('p','',c.action));panel.append(split,action,el('div','detail-breadcrumb','关联概念'),chips(c.links,true));
  }
  function fromHash(){const id=location.hash.startsWith('#node-')?location.hash.slice(6):null;if(id&&byId.has(id)){clearSearch();select(id);if(document.readyState==='complete')document.querySelector('#map').scrollIntoView({block:'start'})}}
  showCase(0);select('core');fromHash();window.addEventListener('hashchange',fromHash);window.addEventListener('load',()=>{if(location.hash.startsWith('#node-'))document.querySelector('#map').scrollIntoView({block:'start'})},{once:true});
})();
