(() => {
  const SHORTS_RE = /^\/shorts\/([^/?#]+)/;

  const redirectIfShorts = () => {
    const m = location.pathname.match(SHORTS_RE);
    if (!m) return;

    const url = new URL('/watch', location.origin);
    url.search = location.search;
    url.searchParams.set('v', m[1]);
    url.hash = location.hash;
    location.replace(url.href);
  };

  // 初回ロード（document_start）
  redirectIfShorts();

  // SPA遷移（YouTube独自イベント）
  document.addEventListener('yt-navigate-finish', redirectIfShorts);

  // 検索結果上部のフィルターチップ「ショート」を非表示
  const hideShortsChips = () => {
    document.querySelectorAll('yt-chip-cloud-chip-renderer').forEach((el) => {
      if (el.dataset.byeShortsHidden) return;
      const t = el.textContent.trim();
      if (t === 'ショート' || t === 'Shorts') {
        el.style.display = 'none';
        el.dataset.byeShortsHidden = '1';
      }
    });
  };
  new MutationObserver(hideShortsChips).observe(document.documentElement, {
    childList: true,
    subtree: true,
  });
})();
