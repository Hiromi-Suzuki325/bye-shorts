(() => {
  const SHORTS_RE = /^\/shorts\/([^/?#]+)/;

  const redirectIfShorts = () => {
    const m = location.pathname.match(SHORTS_RE);
    if (!m) return;
    location.replace(`https://www.youtube.com/watch?v=${m[1]}${location.search}`);
  };

  // 初回ロード（document_start）
  redirectIfShorts();

  // SPA遷移（YouTube独自イベント）
  document.addEventListener('yt-navigate-finish', redirectIfShorts);
})();
