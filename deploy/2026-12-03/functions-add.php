

/* MQ 3 Dec 2026: blog conversion template v1 (pilot posts only). To undo, delete from here to the END line. */
function mq_conv_names() {
	return array( 6558 => 'SAT Test Dates UAE', 6991 => 'SOH CAH TOA', 6557 => 'What is a Percentage', 4007 => 'Maths Tutor in Dubai', 5923 => 'Top 10 Reasons to Hire a Maths Tutor', 5649 => 'Benefits of Maths Tutor Support' );
}
function mq_conv_on() {
	return is_singular( 'post' ) ? array_key_exists( (int) get_queried_object_id(), mq_conv_names() ) : false;
}
function mq_conv_fill( $html ) {
	$n    = mq_conv_names();
	$id   = (int) get_queried_object_id();
	$name = isset( $n[ $id ] ) ? $n[ $id ] : 'blog';
	return str_replace( '%40%40PAGE%40%40', rawurlencode( $name ), $html );
}
function mq_conv_css() {
	$c = <<<'MQCCSS'
/* MQ blog conversion template v1 (3 Dec 2026). One stylesheet for every post type.
   All classes start with .mqc so nothing clashes with the theme, Math Topics or Test Prep styles.
   Colours and words follow the ad page /maths-tutor-in-dubai/: purple #4E2DA8, navy #0F172A, WhatsApp green #1D7A46. */
.mqc{--mqc-ink:#0F172A;--mqc-ink2:#334155;--mqc-ink3:#475569;--mqc-line:#E2E8F0;--mqc-pur:#4E2DA8;--mqc-pur-d:#3F2185;--mqc-pur-t:#F3F0FF;--mqc-pur-l:#DDD3FF;--mqc-wa:#1D7A46;--mqc-wa-d:#166239;--mqc-star:#F59E0B;font-family:'Plus Jakarta Sans',system-ui,-apple-system,'Segoe UI',sans-serif;color:var(--mqc-ink);font-size:17px;line-height:1.6;margin:0 0 48px}
.mqc *,.mqc *::before,.mqc *::after{box-sizing:border-box}
.mqc p{margin:0 0 .7em}
.mqc p:last-child{margin-bottom:0}
.mqc a{color:var(--mqc-pur)}
.mqc-kicker{margin:0 0 6px!important;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--mqc-pur)}
.mqc-title{margin:0 0 8px!important;font-size:clamp(21px,2.4vw,26px);font-weight:800;line-height:1.25;color:var(--mqc-ink);letter-spacing:-.01em}
.mqc-proof{display:flex;flex-wrap:wrap;gap:6px 14px;margin:12px 0 0!important;padding:0;list-style:none;font-size:14px;font-weight:700;color:var(--mqc-ink2)}
.mqc-proof li{display:inline-flex;align-items:center;gap:6px;margin:0}
.mqc-proof li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--mqc-pur);flex:none}
.mqc-proof li.mqc-rating::before{display:none}
.mqc-stars{color:var(--mqc-star);letter-spacing:1px}
/* Buttons: one for the parent, one for the student. Both go to WhatsApp. */
.mqc-btns{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 0}
.mqc .mqc-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:50px;padding:0 20px;border-radius:12px;font-weight:800;font-size:16px;line-height:1.2;text-align:center;text-decoration:none!important;border:2px solid transparent;flex:1 1 220px;max-width:340px}
.mqc .mqc-btn-parent{background:var(--mqc-wa);color:#fff!important}
.mqc .mqc-btn-parent:hover{background:var(--mqc-wa-d)}
.mqc .mqc-btn-student{background:#fff;color:var(--mqc-pur)!important;border-color:var(--mqc-pur)}
.mqc .mqc-btn-student:hover{background:var(--mqc-pur-t)}
.mqc-btn svg{width:20px;height:20px;flex:none}
.mqc-note{margin:10px 0 0!important;font-size:14px;line-height:1.45;color:var(--mqc-ink3)}
.mqc-note a{color:var(--mqc-pur)!important;text-decoration:underline}
/* 1. Offer strip, under the answer */
.mqc-strip{padding:20px 22px;border-radius:18px;background:var(--mqc-pur-t);border:1px solid var(--mqc-pur-l)}
.mqc-strip .mqc-title{font-size:20px}
.mqc-strip p:not(.mqc-title):not(.mqc-kicker){color:var(--mqc-ink2)}
/* 2. Where students lose marks */
.mqc-lose{padding:24px;border-radius:20px;border:1px solid var(--mqc-line);background:#fff}
.mqc-types{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0 0;padding:0;list-style:none}
.mqc-types li{margin:0;padding:12px 14px;border-radius:14px;background:#F8FAFC;border:1px solid var(--mqc-line);font-size:15px;line-height:1.4;color:var(--mqc-ink2)}
.mqc-types b{display:block;font-size:13px;letter-spacing:.06em;color:var(--mqc-pur);margin:0 0 2px}
.mqc-types i{display:block;font-style:normal;color:var(--mqc-ink);font-weight:700;margin:0 0 4px}
.mqc-here{margin:14px 0 0!important;padding:12px 14px;border-left:4px solid var(--mqc-pur);background:var(--mqc-pur-t);border-radius:0 12px 12px 0;font-size:16px}
/* 3. Assessment box (the mid-article box) */
.mqc-assess{padding:24px;border-radius:20px;background:var(--mqc-pur-t);border:1px solid var(--mqc-pur-l)}
.mqc-gets{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0 0;padding:0;list-style:none}
.mqc-gets li{margin:0;padding:12px 14px;border-radius:14px;background:#fff;font-size:15px;line-height:1.4;color:var(--mqc-ink2)}
.mqc-gets strong{display:block;color:var(--mqc-ink);font-size:16px;margin:0 0 2px}
/* 4. Proof: videos and review lines */
.mqc-proofbox{padding:0}
.mqc-vids{display:grid;grid-template-columns:repeat(2,minmax(0,200px));gap:14px;margin:14px 0 18px}
.mqc-vid{position:relative;display:block;width:100%;aspect-ratio:9/16;border:0;padding:0;border-radius:16px;overflow:hidden;cursor:pointer;background:#1E1442 center/cover no-repeat;color:#fff;text-align:left}
.mqc-vid::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,23,42,0) 45%,rgba(15,23,42,.75))}
.mqc-play{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%);width:58px;height:58px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center;z-index:1}
.mqc-play svg{width:22px;height:22px;margin-left:3px;fill:var(--mqc-pur)}
.mqc-vcap{position:absolute;left:12px;right:12px;bottom:12px;z-index:1;font-size:14px;font-weight:700;line-height:1.35}
.mqc-vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0;z-index:2}
.mqc-quotes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}
.mqc-quotes li{margin:0;padding:16px;border-radius:16px;border:1px solid var(--mqc-line);background:#fff;font-size:15px;line-height:1.5}
.mqc-quotes q{display:block;color:var(--mqc-ink);quotes:"\201C" "\201D"}
.mqc-quotes span{display:block;margin:8px 0 0;font-size:13px;color:var(--mqc-ink3)}
/* 5. How it works */
.mqc-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:14px 0 0;padding:0;list-style:none;counter-reset:mqc}
.mqc-steps li{margin:0;padding:16px;border-radius:16px;background:#F8FAFC;border:1px solid var(--mqc-line);font-size:15px;line-height:1.45;color:var(--mqc-ink2);counter-increment:mqc}
.mqc-steps li::before{content:counter(mqc);display:grid;place-items:center;width:32px;height:32px;border-radius:10px;background:var(--mqc-pur);color:#fff;font-weight:800;margin:0 0 10px}
.mqc-steps strong{display:block;color:var(--mqc-ink);font-size:16px;margin:0 0 2px}
/* 6. Parent questions */
.mqc-faq details{border-bottom:1px solid var(--mqc-line);padding:4px 0}
.mqc-faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px;padding:12px 0;font-weight:800;font-size:17px;color:var(--mqc-ink)}
.mqc-faq summary::-webkit-details-marker{display:none}
.mqc-faq summary::after{content:"+";font-size:22px;line-height:1;color:var(--mqc-pur);flex:none}
.mqc-faq details[open] summary::after{content:"\2212"}
.mqc-faq details>div{padding:0 0 14px;color:var(--mqc-ink2);font-size:16px}
/* 7. End box */
.mqc-end{padding:clamp(22px,4vw,34px);border-radius:24px;background:#0F172A;color:#E2E8F0}
.mqc-end .mqc-kicker{color:#C4B5FD}
.mqc-end .mqc-title{color:#fff;font-size:clamp(24px,3vw,30px)}
.mqc-end p:not(.mqc-title):not(.mqc-kicker){color:#CBD5E1}
.mqc-end .mqc-proof{color:#E2E8F0}
.mqc-end .mqc-proof li::before{background:#C4B5FD}
.mqc-end .mqc-btn-student{background:transparent;color:#fff!important;border-color:#fff}
.mqc-end .mqc-btn-student:hover{background:rgba(255,255,255,.08)}
.mqc-end .mqc-note,.mqc-end .mqc-note a{color:#CBD5E1!important}
/* 8. Desktop sidebar card (the theme prints it in the post sidebar; sticky) */
.mqc-side{position:sticky;top:96px;padding:20px;border-radius:20px;background:#fff;border:1px solid var(--mqc-pur-l);box-shadow:0 16px 32px rgba(15,23,42,.08);margin:0}
.mqc-side .mqc-title{font-size:20px}
.mqc-side .mqc-btn{flex:1 1 100%;max-width:none;min-height:46px;font-size:15px}
.mqc-side .mqc-proof{flex-direction:column;gap:4px;font-size:13px}
.mqc-side ul.mqc-ticks{margin:10px 0 0;padding:0;list-style:none;font-size:14px;color:var(--mqc-ink2)}
.mqc-side ul.mqc-ticks li{margin:0 0 4px;padding-left:22px;position:relative}
.mqc-side ul.mqc-ticks li::before{content:"";position:absolute;left:2px;top:6px;width:10px;height:6px;border-left:2px solid var(--mqc-wa);border-bottom:2px solid var(--mqc-wa);transform:rotate(-45deg)}
/* 9. Desktop bottom bar (phones already have the MQ bottom bar) */
.mqc-bar{position:fixed;left:0;right:0;bottom:0;z-index:9990;background:#0F172A;color:#fff;margin:0;transform:translateY(110%);transition:transform .25s ease;box-shadow:0 -8px 24px rgba(15,23,42,.18)}
.mqc-bar.is-on{transform:none}
.mqc-bar-in{max-width:1180px;margin:0 auto;display:flex;align-items:center;gap:18px;padding:12px 24px}
.mqc-bar-text{flex:1;min-width:0;font-size:15px;line-height:1.35;color:#E2E8F0}
.mqc-bar-text strong{color:#fff;font-size:16px}
.mqc-bar .mqc-btn{flex:0 0 auto;min-height:44px;font-size:15px;padding:0 18px;white-space:nowrap}
.mqc-bar .mqc-btn-student{background:transparent;color:#fff!important;border-color:#fff}
.mqc-bar-x{flex:none;width:36px;height:36px;border-radius:50%;border:0;background:rgba(255,255,255,.1);color:#fff;font-size:20px;line-height:1;cursor:pointer}
@media (max-width:1099px){.mqc-bar{display:none}}
@media (max-width:900px){.mqc-steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){
  .mqc{font-size:16px}
  .mqc-types{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
  .mqc-types li{padding:10px 12px;font-size:14px}
  .mqc-gets,.mqc-quotes{grid-template-columns:minmax(0,1fr)}
  .mqc-steps{grid-template-columns:minmax(0,1fr)}
  .mqc-strip,.mqc-lose,.mqc-assess{padding:18px}
  .mqc .mqc-btn{flex:1 1 100%;max-width:none}
  .mqc-vids{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
}
/* BMI badge: highlighted next to the test name (Ghazi, 3 Dec 2026) */
.mqc abbr.mqc-bmi{display:inline-block;padding:1px 8px;border-radius:999px;background:var(--mqc-pur);color:#fff;font-size:.85em;font-weight:800;letter-spacing:.04em;line-height:1.5;text-decoration:none;border:0;cursor:help;vertical-align:baseline;text-transform:none}
.mqc-end abbr.mqc-bmi,.mqc-bar abbr.mqc-bmi{background:#C4B5FD;color:#0F172A}
.mqc-kicker abbr.mqc-bmi{font-size:12px;letter-spacing:.06em}

/* Pilot page fit (3 Dec) */
.mq-post-side .mq-reco{display:none}
.mq-post-side .mqc-side{margin:0 0 24px}
@media (max-width:1099px){.mqc-side{display:none}}
.entry-content .mqc{margin-top:0}

MQCCSS;
	return $c;
}
function mq_conv_side_html() {
	$c = <<<'MQCSIDE'
<aside class="mqc mqc-side" aria-label="Free Maths Assessment Test"><p class="mqc-kicker">Free &middot; 20 minutes</p><p class="mqc-title">Free Maths Assessment Test <abbr class="mqc-bmi" title="Bureau of Math Investigation">BMI</abbr></p><ul class="mqc-ticks"><li>Real maths level, grades 2 to 12</li><li>Why each mark is lost</li><li>Centre or online, one-on-one</li></ul><ul class="mqc-proof"><li class="mqc-rating"><span class="mqc-stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 4.8 from 283 Google reviews</li><li>10,000+ students taught</li><li>IIT Delhi founder</li><li>Money-back guarantee</li></ul><div class="mqc-btns"><a class="mqc-btn mqc-btn-parent" href="https://wa.me/971585791397?text=Hi%2C%20I%20am%20a%20parent.%20I%20read%20the%20%40%40PAGE%40%40%20page.%20I%20would%20like%20the%20Free%20Maths%20Assessment%20Test%20for%20my%20child." rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.7-1.2.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 12 12 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>Book the Free Maths Assessment Test</a><a class="mqc-btn mqc-btn-student" href="https://wa.me/971585791397?text=Hi%2C%20I%20am%20a%20student.%20I%20read%20the%20%40%40PAGE%40%40%20page.%20I%20would%20like%20to%20take%20the%20Free%20Maths%20Assessment%20Test." rel="noopener">I am a student</a></div><p class="mqc-note">Both buttons open WhatsApp. We reply within a day. <abbr class="mqc-bmi" title="Bureau of Math Investigation">BMI</abbr> = Bureau of Math Investigation, the system behind the test. <a href="https://mathquotient.org/bmi/" title="BMI = Bureau of Math Investigation">How the test works</a></p></aside>
MQCSIDE;
	return $c;
}
function mq_conv_bar_html() {
	$c = <<<'MQCBAR'
<div class="mqc mqc-bar" role="region" aria-label="Free Maths Assessment Test"><div class="mqc-bar-in"><p class="mqc-bar-text"><strong>Free Maths Assessment Test <abbr class="mqc-bmi" title="Bureau of Math Investigation">BMI</abbr></strong><br>20 minutes &middot; grades 2 to 12 &middot; &#9733; 4.8 from 283 Google reviews</p><a class="mqc-btn mqc-btn-parent" href="https://wa.me/971585791397?text=Hi%2C%20I%20am%20a%20parent.%20I%20read%20the%20%40%40PAGE%40%40%20page.%20I%20would%20like%20the%20Free%20Maths%20Assessment%20Test%20for%20my%20child." rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.7-1.2.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 12 12 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>Book the Free Maths Assessment Test</a><a class="mqc-btn mqc-btn-student" href="https://wa.me/971585791397?text=Hi%2C%20I%20am%20a%20student.%20I%20read%20the%20%40%40PAGE%40%40%20page.%20I%20would%20like%20to%20take%20the%20Free%20Maths%20Assessment%20Test." rel="noopener">I am a student</a><button type="button" class="mqc-bar-x" aria-label="Close">&#215;</button></div></div>
MQCBAR;
	return $c;
}
function mq_conv_js() {
	$c = <<<'MQCJS'
<script nowprocket data-no-optimize="1" data-no-minify="1">(function(){
document.addEventListener('click',function(e){
 var v=e.target.closest ? e.target.closest('.mqc-vid') : null;
 if(v){ if(v.querySelector('iframe')){return;} var f=document.createElement('iframe'); f.src='https://www.youtube-nocookie.com/embed/'+v.getAttribute('data-yt')+'?autoplay=1'; f.allow='autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen=true; f.title='Video'; v.appendChild(f); return; }
 var x=e.target.closest ? e.target.closest('.mqc-bar-x') : null;
 if(x){ var b=x.closest('.mqc-bar'); b.classList.remove('is-on'); b.setAttribute('data-off','1'); try{sessionStorage.setItem('mqcBarOff','1');}catch(err){} }
});
var bar=document.querySelector('.mqc-bar'); var off=false; try{off=sessionStorage.getItem('mqcBarOff')==='1';}catch(err){}
if(bar){ if(off){bar.setAttribute('data-off','1');} var tick=function(){ if(bar.getAttribute('data-off')){return;} var end=document.querySelector('.mqc-end'); var nearEnd=end ? end.getBoundingClientRect().top < window.innerHeight : false; if(window.scrollY > window.innerHeight * 0.8 ? !nearEnd : false){bar.classList.add('is-on');}else{bar.classList.remove('is-on');} }; window.addEventListener('scroll',tick,{passive:true}); tick(); }
})();</script>
MQCJS;
	return $c;
}
function mq_conv_side() {
	if ( mq_conv_on() ) {
		echo mq_conv_fill( mq_conv_side_html() ); // phpcs:ignore
	}
}
add_action( 'wp_head', function () {
	if ( mq_conv_on() ) {
		echo '<style id="mq-conv">' . mq_conv_css() . '</style>'; // phpcs:ignore
	}
}, 20 );
add_action( 'wp_footer', function () {
	if ( mq_conv_on() ) {
		echo mq_conv_fill( mq_conv_bar_html() ) . mq_conv_js(); // phpcs:ignore
	}
}, 20 );
/* MQ 3 Dec 2026: blog conversion template v1. END */
