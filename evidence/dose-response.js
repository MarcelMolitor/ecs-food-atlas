"use strict";
const DoseResponse=(()=>{
function fraction(c,mid,h){if(![c,mid,h].every(Number.isFinite)||c<0||mid<=0||h<=0)throw Error("Invalid concentration, midpoint or Hill slope");if(c===0)return 0;return 1/(1+Math.exp(h*(Math.log(mid)-Math.log(c))))}
function response(c,mid,h,bottom,top,mode="activation"){if(![bottom,top].every(Number.isFinite)||bottom>top||!["activation","inhibition"].includes(mode))throw Error("Invalid response range or mode");const f=fraction(c,mid,h);return bottom+(top-bottom)*(mode==="activation"?f:1-f)}
function pMid(mid){if(!Number.isFinite(mid)||mid<=0)throw Error("Invalid midpoint");return 6-Math.log10(mid)}
return {fraction,response,pMid};})();if(typeof module!=="undefined")module.exports=DoseResponse;
