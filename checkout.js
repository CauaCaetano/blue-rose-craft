// Página do carrinho + PayPal Smart Buttons
const $ = s => document.querySelector(s);
const fmt = v => 'US$ ' + v.toFixed(2);
function total(){ return getCart().reduce((s, l) => s + BRC[l.id].v * l.q, 0); }
function draw(){
  const c = getCart();
  if (!c.length){
    $('#lines').innerHTML = '<p class="empty">Your cart is empty. <a href="./#products">Explore the collection</a></p>';
    $('#sum').innerHTML = ''; $('#pp').style.display = 'none'; $('#ppmsg').style.display = 'none'; return;
  }
  $('#lines').innerHTML = c.map((l, i) => {
    const p = BRC[l.id];
    return '<div class="line"><img src="' + esc(p.i) + '" alt="" width="84" height="84"><div class="ln"><b>' + esc(p.n) + '</b>' + (l.v ? '<span>' + esc(l.v) + '</span>' : '') +
      '<span class="lq"><button data-i="' + i + '" data-d="-1" aria-label="Less">−</button>' + l.q + '<button data-i="' + i + '" data-d="1" aria-label="More">+</button><button class="rm" data-i="' + i + '" data-d="x">Remove</button></span></div><b class="lp">' + fmt(p.v * l.q) + '</b></div>';
  }).join('');
  $('#sum').innerHTML = '<div><span>Subtotal</span><b>' + fmt(total()) + '</b></div><div><span>Shipping (US)</span><b>Free</b></div><div class="tt"><span>Total</span><b>' + fmt(total()) + '</b></div>';
  $('#pp').style.display = ''; $('#ppmsg').style.display = '';
  document.querySelectorAll('.lq button').forEach(b => b.onclick = () => {
    const c = getCart(), l = c[+b.dataset.i];
    if (b.dataset.d === 'x') { c.splice(+b.dataset.i, 1); setCart(c); draw(); return; } else l.q = Math.max(0, Math.min(9, l.q + (+b.dataset.d)));
    setCart(c); draw();
  });
}
draw();

if (window.paypal){
  paypal.Buttons({
    style: { layout: 'vertical', color: 'gold', shape: 'rect', label: 'checkout' },
    createOrder: (data, actions) => {
      const c = getCart();
      const items = c.map(l => ({
        name: (BRC[l.id].n + (l.v ? ' - ' + l.v : '')).slice(0, 127),
        sku: (l.id + (l.v ? '-' + l.v : '')).replace(/\s+/g, '-').slice(0, 127),
        unit_amount: { currency_code: 'USD', value: BRC[l.id].v.toFixed(2) },
        quantity: String(l.q), category: 'PHYSICAL_GOODS'
      }));
      const t = total().toFixed(2);
      return actions.order.create({
        purchase_units: [{ description: 'Blue Rose - Craft Studio order', items,
          amount: { currency_code: 'USD', value: t, breakdown: { item_total: { currency_code: 'USD', value: t }, shipping: { currency_code: 'USD', value: '0.00' } } } }],
        application_context: { brand_name: 'Blue Rose Craft Studio', shipping_preference: 'GET_FROM_FILE', user_action: 'PAY_NOW' }
      });
    },
    onApprove: (data, actions) => actions.order.capture().then(d => { if (d && d.status === 'COMPLETED'){ localStorage.removeItem('brc_cart'); location.href = 'thanks.html'; } else { $('#ppmsg').textContent = 'Your payment was not completed. Please try again.'; } }),
    onCancel: () => { $('#ppmsg').textContent = 'Payment cancelled. Your cart is saved.'; },
    onError: () => { $('#ppmsg').textContent = 'PayPal could not start the payment right now. Please try again in a few minutes.'; }
  }).render('#pp');
}
