// Only public product references and optional piece counts, never buyer details.
const Inquiry=(()=>{
  const key='eversun.selection.v1';
  const valid=id=>/^(ES\d{3}|p\d{3}_\d{2})$/.test(id);
  const current=new URL(location.href);
  let entries=new Map(),storage;
  try{
    storage=localStorage;
    storage.setItem(key+'.test','1');
    storage.removeItem(key+'.test');
  }catch{storage=null}
  function read(){
    if(!storage)return;
    try{
      const record=JSON.parse(storage.getItem(key)||'null');
      entries=new Map();
      if(!record)return;
      if(!(record.until>Date.now())){storage.removeItem(key);return}
      for(const [id,qty,pack] of record.rows){
        if(valid(id))entries.set(id,{qty:/^\d{1,10}$/.test(qty)?String(qty):'',pack:pack===true});
      }
    }catch{entries.clear()}
  }
  read();
  // Some local file viewers isolate storage by document. Pass only product references.
  const incoming=current.searchParams.get('list');
  if(incoming!==null&&(location.protocol==='file:'||!storage)){
    entries.clear();
    for(const record of incoming.split(',')){
      const [id,qty,pack]=record.split('.');
      if(valid(id))entries.set(id,{qty:/^\d{1,10}$/.test(qty)?qty:'',pack:pack==='p'});
    }
    current.searchParams.delete('list');
    history.replaceState(history.state,'',current);
  }
  function decorate(a){
    if(!a||!a.getAttribute('href')||a.getAttribute('href').startsWith('#'))return;
    const u=new URL(a.href,location.href);
    if(u.origin!==location.origin||!u.pathname.endsWith('.html'))return;
    if(!storage||location.protocol==='file:'){
      const refs=[...entries].map(([id,r])=>id+((r.qty||r.pack)?'.'+r.qty:'')+(r.pack?'.p':''));
      if(refs.length)u.searchParams.set('list',refs.join(','));
      else u.searchParams.delete('list');
      a.href=u.href;
    }
  }
  function paint(){
    document.querySelectorAll('[data-review]').forEach(a=>{
      const single=document.querySelector('[data-product-quote]');
      if(single)a.href=entries.size?'../index.html#contact':single.href;
      a.textContent=entries.size?'Inquiry ('+entries.size+')':a.dataset.review;
    });
    document.querySelectorAll('[data-add]').forEach(b=>{
      const on=entries.has(b.dataset.add);
      b.setAttribute('aria-pressed',String(on));
      b.textContent=on?'✓ Added to inquiry':'+ Add to Inquiry';
      b.setAttribute('aria-label',(on?'Remove from inquiry · ':'Add to inquiry · ')+(b.dataset.label||b.dataset.add));
    });
  }
  function save(){
    try{
      if(storage){
        if(entries.size)storage.setItem(key,JSON.stringify({until:Date.now()+86400000,rows:[...entries].map(([id,r])=>[id,r.qty,r.pack])}));
        else storage.removeItem(key);
      }
    }catch{storage=null}
    paint();
  }
  function change(id,qty,pack){
    if(!valid(id))return;
    entries.set(id,{qty:qty??entries.get(id)?.qty??'',pack:pack??entries.get(id)?.pack??false});
    save();
  }
  function remove(id){entries.delete(id);save()}
  if(incoming!==null)save();
  document.addEventListener('click',e=>{
    const add=e.target.closest('button[data-add]');
    if(add){
      const id=add.dataset.add;
      if(entries.has(id))remove(id);
      else change(id,undefined,add.dataset.pack==='yes');
    }
    decorate(e.target.closest('a[href]'));
  },true);
  document.addEventListener('submit',e=>{
    if(storage&&location.protocol!=='file:')return;
    const form=e.target;
    if(!form.matches('form[role="search"]'))return;
    const a=document.createElement('a');a.href=form.action;
    decorate(a);
    let field=form.querySelector('[name="list"]');
    if(!field){field=document.createElement('input');field.type='hidden';field.name='list';form.append(field)}
    field.value=new URL(a.href).searchParams.get('list')||'';
  });
  function refresh(){
    if(!storage)return;
    read();paint();document.dispatchEvent(new Event('selectionchange-eversun'));
  }
  addEventListener('pageshow',e=>{if(e.persisted)refresh()});
  addEventListener('storage',e=>{if(e.key===key||!e.key)refresh()});
  paint();
  return {change,remove,paint,rows:()=>[...entries],has:id=>entries.has(id)};
})();
