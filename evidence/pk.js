"use strict";
const PK=(()=>{
function rates(half,ka,F){if(![half,ka,F].every(Number.isFinite)||half<=0||ka<=0||F<0||F>1)throw Error("Invalid model parameters");return Math.LN2/half;}
function concentration(t,half,ka,F){const k=rates(half,ka,F);if(!Number.isFinite(t)||t<0)throw Error("Invalid time");const d=ka-k;if(Math.abs(d)<1e-8*Math.max(ka,k))return F*ka*t*Math.exp(-k*t);return F*ka/d*(Math.exp(-k*t)-Math.exp(-ka*t));}
function metrics(half,ka,F){const k=rates(half,ka,F),d=ka-k;const t=Math.abs(d)<1e-8*Math.max(ka,k)?1/k:Math.log1p(d/k)/d;return {k,tmax:F===0?null:t,cmax:concentration(t,half,ka,F),auc:F/k};}
return {concentration,metrics};})();if(typeof module!=="undefined")module.exports=PK;
