// Carrinho (localStorage). build.py troca DATA pelos produtos.
const BRC = /*DATA*/{};
const ROOT = (document.currentScript && document.currentScript.src || '').replace(/cart\.js.*$/, '');
function okLine(l){ const p = l && BRC[l.id]; return !!p && typeof l.v === 'string' && (p.o.length ? p.o.includes(l.v) : l.v === '') && Number.isInteger(l.q) && l.q >= 1 && l.q <= 9; }
function getCart(){ try{ const c = JSON.parse(localStorage.getItem('brc_cart')); return Array.isArray(c) ? c.filter(okLine) : []; }catch(_){ return []; } }
function esc(s){ return String(s).replace(/[&<>"']/g, ch => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch])); }
function setCart(c){ localStorage.setItem('brc_cart', JSON.stringify(c.filter(okLine))); badge(); }
function badge(){ const n = getCart().reduce((s, l) => s + l.q, 0); const b = document.getElementById('cartN'); if (b) b.textContent = n; }
function addCart(id, v, q, toast){
  const c = getCart(); const l = c.find(x => x.id === id && x.v === v);
  if (!okLine({id, v, q})) return;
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
