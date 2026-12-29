(function(){
var m=document.querySelector('nav details');if(!m)return;
document.addEventListener('click',function(e){if(!e.target.closest('nav summary'))m.open=false;});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus();}});
})();
