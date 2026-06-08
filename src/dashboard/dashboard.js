function switchTab(tabId) {
  const tabs = document.querySelectorAll(".tab-content");
  tabs.forEach((tab) => tab.classList.add("hidden-page"));

  document.getElementById(tabId).classList.remove("hidden-page");

  const btns = document.querySelectorAll(".nav-btn");
  btns.forEach((btn) => {
    btn.classList.remove("bg-blue-50", "text-brandBlue");
    btn.classList.add("text-slate-500");
  });

  const activeBtn = document.getElementById("btn-" + tabId);
  activeBtn.classList.remove("text-slate-500");
  activeBtn.classList.add("bg-blue-50", "text-brandBlue");
}