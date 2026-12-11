/* Tap-to-load video: keeps 5 YouTube iframes off the page until someone taps one. */
document.querySelectorAll('.be-vid__frame[data-yt]').forEach(function(b){
  var id=b.getAttribute('data-yt');
  if(id && id.indexOf('[')!==0){b.style.backgroundImage='url(https://i.ytimg.com/vi/'+id+'/hqdefault.jpg)';}
  b.addEventListener('click',function(){
    if(!id || id.indexOf('[')===0) return;
    b.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" title="'+(b.getAttribute('aria-label')||'Client video')+'" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
  },{once:true});
});
