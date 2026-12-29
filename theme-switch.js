(function initThemeSwitcher(){
  "use strict";
  var KEY = "mmtm-theme-v1";
  var THEMES = [
    { id: "grove", name: "苍林琥珀" },
    { id: "frost", name: "霜白海盐" },
    { id: "paper", name: "暖纸书卷" }
  ];
  function valid(id){
    return THEMES.some(function(theme){ return theme.id === id; });
  }
  function stored(){
    try{ return localStorage.getItem(KEY); }catch(e){ return null; }
  }
  function current(){
    var id = document.documentElement.dataset.theme;
    return valid(id) ? id : "grove";
  }
  function paint(id, persist){
    var theme = THEMES.filter(function(item){ return item.id === id; })[0] || THEMES[0];
    document.documentElement.dataset.theme = theme.id;
    if (persist){
      try{ localStorage.setItem(KEY, theme.id); }catch(e){}
    }
    var button = document.getElementById("theme-toggle");
    if (button){
      var name = button.querySelector(".side-theme-name");
      if (name) name.textContent = theme.name;
      button.title = "切换风格（当前：" + theme.name + "）";
      button.setAttribute("aria-label", "切换风格，当前：" + theme.name);
    }
  }
  function bind(){
    var initial = stored();
    paint(valid(initial) ? initial : "grove", false);
    var button = document.getElementById("theme-toggle");
    if (!button || button.dataset.themeBound) return;
    button.dataset.themeBound = "1";
    button.addEventListener("click", function(){
      var index = 0;
      for (var i = 0; i < THEMES.length; i++){
        if (THEMES[i].id === current()){ index = i; break; }
      }
      paint(THEMES[(index + 1) % THEMES.length].id, true);
    });
  }
  window.addEventListener("storage", function(event){
    if (event.key === KEY && valid(event.newValue)) paint(event.newValue, false);
  });
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bind);
  else bind();
  window.MMTMTheme = {
    themes: THEMES.slice(),
    current: current,
    set: function(id){ if (valid(id)) paint(id, true); }
  };
})();
