"use strict";
const PKPD=(()=>{
const pk=typeof module!=="undefined"?require("./pk.js"):PK;
const pd=typeof module!=="undefined"?require("./dose-response.js"):DoseResponse;
function point(t,half,ka,F,scale,mid,h,mode="activation"){
if(!Number.isFinite(scale)||scale<=0)throw Error("Invalid theoretical concentration scale");
const c=pk.concentration(t,half,ka,F)*scale;
return {concentration:c,response:pd.response(c,mid,h,0,100,mode)};
}
return {point};})();if(typeof module!=="undefined")module.exports=PKPD;
