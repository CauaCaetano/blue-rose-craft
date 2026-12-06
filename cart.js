// Carrinho (localStorage). build.py troca DATA pelos produtos.
const BRC = {"wildflower-meadow": {"n": "Wildflower Meadow Embroidery Kit", "v": 19.99, "i": "img/p/floral-1.webp", "o": ["Beautiful Berry", "Secret Garden", "Love Life I", "Love Life II"]}, "purple-lily": {"n": "Purple Lily Embroidery Kit", "v": 20.99, "i": "img/p/lily-1.webp", "o": []}, "animal-embroidery": {"n": "Beginner Animal Embroidery Kit", "v": 24.99, "i": "img/p/animal-2.webp", "o": ["Horse", "Butterfly", "Mermaid", "Turtle", "Sheep", "Fox"]}, "punch-needle": {"n": "Punch Needle Starter Kit", "v": 20.99, "i": "img/p/punch-1.webp", "o": []}, "crochet-flower-basket": {"n": "Crochet Flower Basket Kit", "v": 29.99, "i": "img/p/basket-5.webp", "o": []}, "crochet-tool-set": {"n": "Crochet Tool Set with Case", "v": 24.99, "i": "img/p/tools-4.webp", "o": []}, "gold-crane-scissors": {"n": "Gold Crane Embroidery Scissors", "v": 19.99, "i": "img/p/scissors-3.webp", "o": []}, "diamond-painting": {"n": "Diamond Painting Kit 20 \u00d7 30 cm", "v": 21.99, "i": "img/p/diamond-1.webp", "o": []}, "embroidery-essentials": {"n": "Embroidery Essentials Kit (Wildflower Meadow Kit + Scissors)", "v": 34.99, "i": "img/p/floral-1.webp", "o": ["Beautiful Berry", "Secret Garden", "Love Life I", "Love Life II"]}, "embroidery-lovers": {"n": "Embroidery Lover's Kit (Wildflower Meadow Kit + Purple Lily Kit + Scissors)", "v": 49.99, "i": "img/p/floral-1.webp", "o": ["Beautiful Berry", "Secret Garden", "Love Life I", "Love Life II"]}, "crochet-starter": {"n": "Crochet Starter Bundle (Crochet Flower Basket Kit + Crochet Tool Set with Case)", "v": 49.99, "i": "img/p/basket-5.webp", "o": []}};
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
