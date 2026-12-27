const button = document.querySelector("#forward");
const body = document.querySelector("body");
button.addEventListener("pointerdown",()=>{console.log("前进中")});
body.addEventListener("pointerup",()=>{console.log("停止")});
button.addEventListener("pointercancel",()=>{console.log("网页链接导致停车")})