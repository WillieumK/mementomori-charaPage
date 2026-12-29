(function initSiteWidgets(){
  "use strict";
  var GROUP = "794670182";
  var BILI_URL = "https://space.bilibili.com/51251981";
  function initSideWheel(){
    var side = document.getElementById("side");
    if (!side) return;
    side.addEventListener("wheel", function(e){
      /* 触屏/窄屏抽屉保持原生行为；桌面端把滚轮完全隔离在侧栏内 */
      if (window.matchMedia("(max-width:768px)").matches || e.ctrlKey || !e.deltaY) return;
      if (side.scrollHeight <= side.clientHeight + 1){
        e.preventDefault();
        return;
      }
      var atTop = side.scrollTop <= 0;
      var atBottom = side.scrollTop + side.clientHeight >= side.scrollHeight - 1;
      if ((e.deltaY < 0 && atTop) || (e.deltaY > 0 && atBottom)) e.preventDefault();
    }, { passive:false });
  }
  function init(){
    if (document.getElementById("site-links")) return;
    var wrap = document.createElement("div");
    wrap.id = "site-links";
    wrap.className = "site-links";
    wrap.setAttribute("aria-label", "站长与反馈");
    wrap.innerHTML =
      '<a class="site-link site-link-bili" href="' + BILI_URL + '" target="_blank" rel="noopener noreferrer" title="B 站空间：时间轴的交错" aria-label="打开 B 站空间：时间轴的交错" data-tip="B 站 · 时间轴的交错"><img src="bili-icon.svg" alt="" width="20" height="20"></a>'
      + '<button type="button" class="site-link site-link-qq" id="site-qq-copy" title="QQ 反馈群 ' + GROUP + ' · 点击复制群号" aria-label="复制 QQ 反馈群号 ' + GROUP + '" data-tip="QQ 反馈群 ' + GROUP + ' · 点击复制"><img src="qq-icon.svg" alt="" width="20" height="20"></button>';
    document.body.appendChild(wrap);
    var toast = document.createElement("div");
    toast.id = "site-toast";
    toast.className = "site-toast";
    toast.setAttribute("role", "status");
    toast.setAttribute("aria-live", "polite");
    document.body.appendChild(toast);
    var timer = null;
    function show(msg){
      toast.textContent = msg;
      toast.classList.add("show");
      if (timer) clearTimeout(timer);
      timer = setTimeout(function(){ toast.classList.remove("show"); }, 2200);
    }
    function fallbackCopy(){
      var ta = document.createElement("textarea");
      ta.value = GROUP;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      ta.style.top = "0";
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try{ ok = document.execCommand("copy"); }catch(e){}
      document.body.removeChild(ta);
      show(ok ? "已复制 QQ 反馈群号：" + GROUP : "QQ 反馈群号：" + GROUP);
    }
    function copyGroup(){
      if (navigator.clipboard && navigator.clipboard.writeText){
        navigator.clipboard.writeText(GROUP).then(function(){
          show("已复制 QQ 反馈群号：" + GROUP);
        }, fallbackCopy);
      } else {
        fallbackCopy();
      }
    }
    var btn = document.getElementById("site-qq-copy");
    if (btn) btn.addEventListener("click", copyGroup);
    initSideWheel();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
