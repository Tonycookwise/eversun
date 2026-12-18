// Shared both-catalog and New Arrivals search.
function normalized(value){
  return value.toLowerCase().replace(/\bes[\s-]+(?=\d)/g,'es')
    .replace(/\bfood\s+tongs?\b/g,'kitchen tongs').replace(/\btea\s+balls?\b/g,'tea infuser')
    .replace(/\bshears\b/g,'scissors').replace(/\btea\s+strainers?\b/g,'tea infuser').replace(/\bxmas\b/g,'christmas')
    .replace(/\b(?:packaged|packaging|packages|packs)\b/g,'pack')
    .replace(/[^a-z0-9]+/g,' ').trim();
}
function searchTerms(q){
  const s=normalized(q);
  if(q.trim()&&!s)return ['∅'];
  return s==='kitchen tongs'?[s]:s.split(' ').filter(Boolean);
}
function matchesSearch(value,terms){
  return terms.every(t=>value.includes(t)||(t.length>4&&t.endsWith('s')&&value.includes(t.slice(0,-1))));
}
function newItem([code,name,family,page,info,themes,paired,keywords]){
  const search=normalized([code,name,family,info,themes,keywords,paired?'packaging':''].join(' '));
  return {code,name,family,page,info,themes:themes.split('|'),paired,search};
}
function arrivalPhoto(it,pack=false){
  return 'images/new-arrivals/'+it.code+(pack&&it.paired?'-pack':'')+'.webp';
}
