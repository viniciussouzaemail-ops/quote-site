/* ===== CONTATOS DO SITE DA QUOTE: troque aqui e o site inteiro (home, privacidade e 404) se atualiza ===== */
const CONTATO={
  nome:'Talita Zonatto',
  cargo:'Projetos',
  whatsapp:'5511965228456',            // só números, com 55 + DDD
  telefone:'+55 11 96522-8456',
  mensagemWhatsApp:'Olá! Vim pelo site da Quote e quero conversar sobre imprensa.',
  /* Sem googleForm, o formulário abre o WhatsApp com a mensagem pronta.
     Para receber por planilha, preencha assim e os campos de e-mail e WhatsApp aparecem sozinhos:
     {url:'https://docs.google.com/forms/d/e/ID/formResponse',campos:{nome:'entry.1',email:'entry.2',whatsapp:'entry.3',mensagem:'entry.4'}} */
  googleForm:null
};
const waLink=t=>'https://wa.me/'+CONTATO.whatsapp+'?text='+encodeURIComponent(t||CONTATO.mensagemWhatsApp);
document.querySelectorAll('[data-wa]').forEach(a=>a.href=waLink());
document.querySelectorAll('[data-tel]').forEach(e=>e.textContent=CONTATO.telefone);
document.querySelectorAll('[data-nome]').forEach(e=>e.textContent=CONTATO.nome);
document.querySelectorAll('[data-cargo]').forEach(e=>e.textContent=CONTATO.cargo);
