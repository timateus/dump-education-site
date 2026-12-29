(function(){
var nav=performance.getEntriesByType('navigation')[0],stop=!location.hash||(nav&&nav.type!=='navigate');
function go(){var s=!stop&&document.getElementById(location.hash.slice(1));if(s)s.scrollIntoView({behavior:'instant'});}
['wheel','touchstart','keydown','mousedown'].forEach(function(e){addEventListener(e,function(){stop=true;},{once:true,passive:true});});
go();addEventListener('DOMContentLoaded',go);addEventListener('load',function(){go();setTimeout(go,300);});
})();
