const siteRoot = new URL("../", document.currentScript.src);

if ("serviceWorker" in navigator) {
  navigator.serviceWorker.register(new URL("sw.js", siteRoot), { scope: siteRoot.pathname });
}
