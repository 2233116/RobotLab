const control = {
    forward: 0,turn: 0
};
function stopCar()
{
    console.log("停止");
    control.forward = 0;
    control.turn = 0;
    updateDisplay();
}
function updateDisplay()
{
    forward.textContent = `前进: ${control.forward}`;
    turn.textContent = `转向: ${control.turn}`;
} 
function updateData(event)
{
    if(event.target.id === "forward")
        {
            control.forward = 10;
            control.turn = 0;
        } 
    else if(event.target.id === "back")
        {
            control.forward = -10;
            control.turn = 0;
        }
    else if(event.target.id === "left")
        {
            control.forward = 0;
            control.turn = -10;
        }
    else if(event.target.id === "right")
        {
            control.forward = 0;
            control.turn = 10;
        }

}
const button = document.querySelector(".controls");
const forward = document.querySelector("#forward-data");
const turn = document.querySelector("#turn-data");
updateDisplay();
button.addEventListener("pointerdown",(event)=>{button.setPointerCapture(event.pointerId);updateData(event);updateDisplay()});
button.addEventListener("pointerup",()=>{ stopCar();});
button.addEventListener("pointercancel",()=>{ stopCar();})