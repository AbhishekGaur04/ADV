const languageDialog = document.querySelector('#language-dialog');
const inquiryDialog = document.querySelector('#inquiry-dialog');
let language = 'en';
let selectedFilter = 'all';
const answers = {
  consultation: {en:'Ask about available consultation times and whether Kota or Jaipur is suitable for your matter.',hi:'परामर्श के उपलब्ध समय और अपने मामले के लिए कोटा या जयपुर के बारे में पूछें।'},
  documents: {en:'Prepare a brief timeline and copies of relevant notices, orders or agreements. The advocate can confirm the documents needed.',hi:'एक संक्षिप्त घटनाक्रम और संबंधित नोटिस, आदेश या अनुबंध की प्रतियाँ तैयार रखें। आवश्यक दस्तावेज़ों की पुष्टि अधिवक्ता करेंगे।'},
  fees: {en:'Ask the advocate to confirm fees, scope of work and engagement terms before proceeding.',hi:'आगे बढ़ने से पहले अधिवक्ता से शुल्क, कार्य का दायरा और नियुक्ति की शर्तों की पुष्टि करें।'}
};
function updateAnswer(){document.querySelector('#inquiry-answer').textContent=answers[document.querySelector('#inquiry-topic').value][language];}
function filterCards(){let count=0;document.querySelectorAll('[data-category]').forEach(card=>{card.hidden=selectedFilter!=='all'&&!card.dataset.category.split(' ').includes(selectedFilter);if(!card.hidden)count++;});document.querySelector('#filter-status').textContent=language==='hi'?`${count} कार्य क्षेत्र दिखाए गए।`:`${count} practice areas shown.`;}
function setLanguage(value){language=value==='hi'?'hi':'en';document.documentElement.lang=language;document.querySelectorAll('[data-en][data-hi]').forEach(el=>{el.textContent=el.dataset[language];});document.querySelector('#language-open').textContent=language==='hi'?'EN / हिन्दी':'हिन्दी / EN';try{localStorage.setItem('meena-language',language);}catch{}filterCards();updateAnswer();}
document.querySelectorAll('[data-language]').forEach(button=>button.addEventListener('click',()=>{setLanguage(button.dataset.language);languageDialog.close();}));
document.querySelector('#language-open').addEventListener('click',()=>languageDialog.showModal());
document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{selectedFilter=button.dataset.filter;document.querySelectorAll('[data-filter]').forEach(b=>{b.classList.toggle('active',b===button);b.setAttribute('aria-pressed',String(b===button));});filterCards();}));
document.querySelectorAll('[data-inquiry]').forEach(button=>button.addEventListener('click',()=>{updateAnswer();inquiryDialog.showModal();}));
document.querySelector('#inquiry-close').addEventListener('click',()=>inquiryDialog.close());
document.querySelector('#inquiry-topic').addEventListener('change',updateAnswer);
let stored;try{stored=localStorage.getItem('meena-language');}catch{}
if(stored==='hi'||stored==='en')setLanguage(stored);else{filterCards();languageDialog.showModal();}
