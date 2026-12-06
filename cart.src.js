// Carrinho (localStorage). build.py troca DATA pelos produtos.
const BRC = /*DATA*/{};
const ROOT = (document.currentScript && document.currentScript.src || '').replace(/cart\.js.*$/, '');
function getCart(){ try{ return JSON.parse(localStorage.getItem('brc_cart')) || []; }catch(_){ return []; } }
function setCart(c){ localStorage.setItem('brc_cart', JSON.stringify(c.filter(l => BRC[l.id] && l.q > 0))); badge(); }
function badge(){ const n = getCart().reduce((s, l) => s + l.q, 0); const b = document.getElementById('cartN'); if (b) b.textContent = n; }
function addCart(id, v, q, toast){
  const c = getCart(); const l = c.find(x => x.id === id && x.v === v);
  if (l) l.q = Math.min(9, l.q + q); else c.push({id, v, q});
  setCart(c);
  if (toast){
    let t = document.getElementById('toast');
    if (!t){ t = document.createElement('div'); t.id = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t); }
    t.innerHTML = 'Added to your cart <a href="' + ROOT + 'cart.html">View cart &amp; checkout</a>';
    t.classList.add('show'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('show'), 5000);
  }
}
badge();
