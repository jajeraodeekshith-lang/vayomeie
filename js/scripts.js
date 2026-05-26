document.addEventListener('DOMContentLoaded', ()=>{
  // set year
  const year = document.getElementById('year'); if(year) year.textContent = new Date().getFullYear();

  // product modal logic
  const modal = document.getElementById('product-modal');
  const modalName = document.getElementById('modal-name');
  const modalDesc = document.getElementById('modal-desc');
  const modalPrice = document.getElementById('modal-price');
  const modalImage = document.getElementById('modal-image');

  function openModal(card){
    const name = card.dataset.name || '';
    const price = card.dataset.price || '';
    const desc = card.dataset.desc || '';
    const img = card.querySelector('img')?.src || '';
    modalName.textContent = name;
    modalDesc.textContent = desc;
    modalPrice.textContent = price;
    modalImage.src = img;
    modal.setAttribute('aria-hidden','false');
  }

  function closeModal(){
    modal.setAttribute('aria-hidden','true');
  }

  document.querySelectorAll('.view-product').forEach(btn=>{
    btn.addEventListener('click', (e)=>{
      const card = e.target.closest('.product-card');
      if(card) openModal(card);
    });
  });

  document.querySelectorAll('.modal-close').forEach(b=>b.addEventListener('click', closeModal));
  modal.addEventListener('click', (e)=>{ if(e.target===modal) closeModal(); });
});
