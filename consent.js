/*
 * Cookie / ads consent for hukinteractive.com.
 * Load it synchronously in <head>, before any other script:
 *   <script src="/consent.js"></script>                 pages that may show AdSense
 *   <script src="/consent.js" data-ads="off"></script>  app pages without ads: no banner on load,
 *                                                       only via "Cookie settings"
 * Nothing from Google ads loads before the visitor presses "Accept".
 * The choice is kept in localStorage (no cookie). Any element with
 * [data-cookie-settings] reopens the banner.
 */
(function () {
  "use strict";

  var KEY = "huk-consent-v1";
  var ADSENSE_SRC =
    "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5303891145826475";
  var me = document.currentScript;
  var adsOnThisPage = !(me && me.getAttribute("data-ads") === "off");

  // Google Consent Mode v2: everything denied until the visitor accepts.
  window.dataLayer = window.dataLayer || [];
  function gtag() {
    window.dataLayer.push(arguments);
  }
  window.gtag = window.gtag || gtag;
  gtag("consent", "default", {
    ad_storage: "denied",
    ad_user_data: "denied",
    ad_personalization: "denied",
    analytics_storage: "denied",
  });

  function read() {
    try {
      var v = window.localStorage.getItem(KEY);
      return v === "granted" || v === "denied" ? v : null;
    } catch (e) {
      return null;
    }
  }

  function save(v) {
    try {
      window.localStorage.setItem(KEY, v);
    } catch (e) {
      /* private mode: the choice lasts for this page only */
    }
  }

  function grantConsent() {
    gtag("consent", "update", {
      ad_storage: "granted",
      ad_user_data: "granted",
      ad_personalization: "granted",
      analytics_storage: "denied",
    });
  }

  var adsLoaded = false;
  function loadAds() {
    if (adsLoaded || !adsOnThisPage) return;
    adsLoaded = true;
    var s = document.createElement("script");
    s.async = true;
    s.src = ADSENSE_SRC;
    s.crossOrigin = "anonymous";
    document.head.appendChild(s);
  }

  // First-party cookies AdSense may have set on this domain.
  function clearAdCookies() {
    var names = ["__gads", "__gpi", "__eoi", "FCNEC"];
    var host = window.location.hostname;
    var domains = ["", host, "." + host];
    var parts = host.split(".");
    if (parts.length > 2) domains.push("." + parts.slice(-2).join("."));
    names.forEach(function (n) {
      domains.forEach(function (d) {
        document.cookie =
          n + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + (d ? "; domain=" + d : "");
      });
    });
  }

  var state = read();
  if (state === "granted") {
    grantConsent();
    loadAds();
  }

  // ---------- banner ----------
  var CSS =
    ".huk-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:1000;max-width:640px;margin:0 auto;" +
    "background:#10131f;color:#eef1ff;border:1px solid #7680c0;border-radius:16px;padding:18px 20px;" +
    "box-shadow:0 12px 40px rgba(0,0,0,.5);font:15px/1.55 Inter,-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif}" +
    ".huk-consent[hidden]{display:none}" +
    ".huk-consent h2{font-family:inherit;font-weight:700;font-size:16px;line-height:1.3;margin:0 0 6px;color:#eef1ff;letter-spacing:0}" +
    ".huk-consent p{margin:0 0 14px;color:#d5daf2}" +
    ".huk-consent a{color:#c4ccff;text-decoration:underline;text-underline-offset:3px}" +
    ".huk-consent .huk-consent-actions{display:flex;gap:10px;flex-wrap:wrap}" +
    ".huk-consent button{flex:1 1 120px;min-height:44px;padding:10px 18px;border-radius:999px;cursor:pointer;" +
    "font-family:inherit;font-weight:700;font-size:15px;line-height:1;background:#eef1ff;color:#07080f;border:2px solid #eef1ff}" +
    ".huk-consent button:hover{background:#ffffff}" +
    ".huk-consent a:focus-visible,.huk-consent button:focus-visible{outline:3px solid #ffd166;outline-offset:3px}";

  var banner = null;
  var returnFocusTo = null;

  function build() {
    if (banner) return banner;
    var style = document.createElement("style");
    style.textContent = CSS;
    document.head.appendChild(style);

    banner = document.createElement("section");
    banner.className = "huk-consent";
    banner.setAttribute("aria-labelledby", "huk-consent-title");
    banner.hidden = true;
    banner.innerHTML =
      '<h2 id="huk-consent-title">Cookies and ads</h2>' +
      "<p>This site can show ads from Google AdSense. Google uses cookies for that and may personalise ads. " +
      "Nothing from Google ads loads unless you accept. You can change your choice any time with " +
      "“Cookie settings” at the bottom of every page. " +
      '<a href="/privacy/#cookies">Privacy Policy</a></p>' +
      '<div class="huk-consent-actions">' +
      '<button type="button" data-choice="granted">Accept</button>' +
      '<button type="button" data-choice="denied">Reject</button>' +
      "</div>";

    banner.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest("button[data-choice]") : null;
      if (btn) choose(btn.getAttribute("data-choice"));
    });
    banner.addEventListener("keydown", function (e) {
      // Escape only closes the banner once a choice exists; it never counts as a choice.
      if (e.key === "Escape" && read()) hide();
    });

    // Keep it early in the tab order, right after the skip link.
    var skip = document.querySelector(".skip-link");
    if (skip && skip.parentNode === document.body) {
      document.body.insertBefore(banner, skip.nextSibling);
    } else {
      document.body.insertBefore(banner, document.body.firstChild);
    }
    return banner;
  }

  function show(moveFocus) {
    build().hidden = false;
    if (moveFocus) banner.querySelector("button").focus();
  }

  function hide() {
    if (!banner) return;
    var hadFocus = banner.contains(document.activeElement);
    banner.hidden = true;
    if (hadFocus && returnFocusTo && document.contains(returnFocusTo)) returnFocusTo.focus();
    returnFocusTo = null;
  }

  function choose(v) {
    var before = read();
    save(v);
    if (v === "granted") {
      grantConsent();
      loadAds();
      hide();
      return;
    }
    gtag("consent", "update", {
      ad_storage: "denied",
      ad_user_data: "denied",
      ad_personalization: "denied",
      analytics_storage: "denied",
    });
    clearAdCookies();
    hide();
    // The ads script cannot be unloaded; a reload starts the page without it.
    if (before === "granted" && adsLoaded) window.location.reload();
  }

  function init() {
    document.addEventListener("click", function (e) {
      var t = e.target.closest ? e.target.closest("[data-cookie-settings]") : null;
      if (!t) return;
      e.preventDefault();
      returnFocusTo = t;
      show(true);
    });
    if (!read() && adsOnThisPage) show(false);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
