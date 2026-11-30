"use strict";
const Kinetics=(()=>{
function validate(s,i,km,ki){if(![s,i,km,ki].every(Number.isFinite)||s<0||i<0||km<=0||ki<=0)throw Error("Invalid kinetic parameters.");}
function factors(i,ki,mode="competitive",kis=ki){if(!Number.isFinite(kis)||kis<=0)throw Error("Invalid Ki prime.");switch(mode){case "competitive":return [1+i/ki,1];case "noncompetitive":return [1+i/ki,1+i/ki];case "uncompetitive":return [1,1+i/kis];case "mixed":return [1+i/ki,1+i/kis];default:throw Error("Unknown inhibition mode.");}}
function velocity(s,i,km,ki,mode="competitive",kis=ki){validate(s,i,km,ki);const [a,b]=factors(i,ki,mode,kis);return s/(a*km+b*s);}
function metrics(s,i,km,ki,mode="competitive",kis=ki){validate(s,i,km,ki);if(s===0)throw Error("Relative activity requires positive substrate.");const [a,b]=factors(i,ki,mode,kis);const [a1,b1]=factors(1,ki,mode,kis);return {relative:velocity(s,i,km,ki,mode,kis)/velocity(s,0,km,ki,mode,kis),apparentKm:km*a/b,relativeVmax:1/b,ic50:(km+s)/((a1-1)*km+(b1-1)*s)};}
return {velocity,metrics};})();
if(typeof module!=="undefined")module.exports=Kinetics;
