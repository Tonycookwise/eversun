const pack=document.getElementById('pack'),add=document.querySelector('[data-add]');
const sku=add.dataset.add;
function updatePack(){
  add.dataset.pack=pack.checked?'yes':'no';
  for(const id of ['quote','book']){
    const link=document.getElementById(id),url=new URL(link.href);
    if(pack.checked)url.searchParams.set('pack','1');
    else url.searchParams.delete('pack');
    link.href=url.href;
  }
  Inquiry.paint();
}
function readPack(){
  const selected=Inquiry.rows().find(([code])=>code===sku);
  pack.checked=selected?selected[1].pack:new URL(location.href).searchParams.get('pack')==='1';
  updatePack();
}
pack.addEventListener('change',()=>{
  updatePack();
  if(Inquiry.has(sku))Inquiry.change(sku,undefined,pack.checked);
});
document.addEventListener('selectionchange-eversun',readPack);
readPack();
