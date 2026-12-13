/* Service Worker 登録（オフライン対応・2回目以降の即時表示） */
(function () {
  if (!("serviceWorker" in navigator) || location.protocol === "file:") return;
  // このファイルは assets/ にあるので、その1つ上がサイトのルート
  var root = new URL("../", document.currentScript.src);
  window.addEventListener("load", function () {
    navigator.serviceWorker.register(new URL("sw.js", root).href, { scope: root.pathname }).catch(function () {});
  });
})();
