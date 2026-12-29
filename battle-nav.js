(function initBattleSubmenu(){
  "use strict";
  const buttons = document.querySelectorAll(".side-battle-toggle");
  for (const button of buttons){
    const id = button.getAttribute("aria-controls");
    const panel = id ? document.getElementById(id) : null;
    if (!panel) continue;
    function setOpen(open){
      button.setAttribute("aria-expanded", open ? "true" : "false");
      button.setAttribute("aria-label", (open ? "收起" : "展开") + "战斗机制与计算式目录");
      button.title = (open ? "收起" : "展开") + "战斗目录";
      panel.hidden = !open;
    }
    setOpen(button.getAttribute("aria-expanded") === "true" && !panel.hidden);
    button.addEventListener("click", function(){
      setOpen(button.getAttribute("aria-expanded") !== "true");
    });
  }
})();
