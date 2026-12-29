const control = {
    forward: 0,turn: 0
};
const button = document.querySelector("#forward");
const forward = document.querySelector("#forward-data");
const turn = document.querySelector("#turn-data");
function stopCar(){
    console.log("停止");
    control.forward = 0;
    control.turn = 0;
    forward.textContent = `前进: ${control.forward}`;
    turn.textContent = `转向: ${control.turn}`;
}
function updateDisplay(){
    forward.textContent = `前进: ${control.forward}`;
    turn.textContent = `转向: ${control.turn}`;
} 
updateDisplay();
button.addEventListener("pointerdown",(event)=>{control.forward = 10; button.setPointerCapture(event.pointerId);updateDisplay()});
button.addEventListener("pointerup",()=>{ stopCar();});
button.addEventListener("pointercancel",()=>{ stopCar();})
