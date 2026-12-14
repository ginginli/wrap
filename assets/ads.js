// =============================================================================
// Рекламные блоки (единая точка подключения)
// Подключается на каждой странице: <script src="/assets/ads.js" defer></script>
// Все новые страницы должны подключать этот файл, чтобы не дублировать код.
// =============================================================================

(function () {
  "use strict";

  // Порядок важен: контейнер вставляется раньше своего скрипта.
  var ADS = [
    { type: "script", src: "https://abscloud.org/1/c7876f74ba0fe7b7ab8182e3ccb7aceb" },
    { type: "script", src: "https://araplhn.org/4/7f167cb9c99caea069939e7f12051de9" },
    {
      type: "script",
      src: "https://bauval.org/21/e121670fdbfdfd1fdc58b02fb62b1862",
      async: true,
      fetchpriority: "high"
    },
    { type: "container", id: "container-e121670fdbfdfd1fdc58b02fb62b1862" },
    { type: "script", src: "https://bauval.org/14/c9efc7a142f95a0660ef5051dce741eb" }
  ];

  function mount() {
    var fragment = document.createDocumentFragment();

    ADS.forEach(function (ad) {
      if (ad.type === "container") {
        var box = document.createElement("div");
        box.id = ad.id;
        // Резервируем высоту заранее, чтобы вставка блока не вызывала сдвиг макета (CLS)
        box.style.minHeight = "280px";
        fragment.appendChild(box);
        return;
      }

      var script = document.createElement("script");
      script.src = ad.src;
      script.setAttribute("data-cfasync", "false");
      if (ad.async) script.async = true;
      if (ad.fetchpriority) script.setAttribute("fetchpriority", ad.fetchpriority);
      fragment.appendChild(script);
    });

    document.body.appendChild(fragment);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mount);
  } else {
    mount();
  }
})();
