"use strict";
const Binding=(()=>{
function occupancy(l,k,c=0,kc=1){if(![l,k,c,kc].every(Number.isFinite)||l<0||c<0||k<=0||kc<=0)throw Error("Invalid free concentration or affinity.");const a=l/k,b=c/kc,z=1+a+b;if(!Number.isFinite(z))throw Error("Ratio out of range.");return {ligand:a/z,competitor:b/z,free:1/z};}
function apparentKd(k,c,kc){if(![k,c,kc].every(Number.isFinite)||k<=0||c<0||kc<=0)throw Error("Invalid parameters.");return k*(1+c/kc);}
return {occupancy,apparentKd};})();if(typeof module!=="undefined")module.exports=Binding;
