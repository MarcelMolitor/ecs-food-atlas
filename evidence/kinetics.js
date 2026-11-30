"use strict";
const Kinetics=(()=>{
function validate(s,i,km,ki){if(![s,i,km,ki].every(Number.isFinite)||s<0||i<0||km<=0||ki<=0)throw Error("Invalid kinetic parameters.");}
function velocity(s,i,km,ki){validate(s,i,km,ki);return s/(km*(1+i/ki)+s);}
function metrics(s,i,km,ki){validate(s,i,km,ki);if(s===0)throw Error("Relative activity requires positive substrate.");return {relative:velocity(s,i,km,ki)/velocity(s,0,km,ki),apparentKm:km*(1+i/ki),ic50:ki*(1+s/km)};}
return {velocity,metrics};})();
if(typeof module!=="undefined")module.exports=Kinetics;
