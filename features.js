// Keys for the full-size screenshots on the Features page: Esc closes one, the left and right arrows go to the
// previous and next one of its area. The page works without this; it only presses the links the lightbox already has.
document.addEventListener("keydown", event => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
    return;
  }
  const open = document.querySelector(".lightbox:target");
  if (!open) {
    return;
  }
  const selector = {Escape: "a.lb-close", ArrowLeft: "a.lb-prev", ArrowRight: "a.lb-next"}[event.key];
  const link = selector && open.querySelector(selector);
  if (link) {
    event.preventDefault();
    link.click();
  }
});
