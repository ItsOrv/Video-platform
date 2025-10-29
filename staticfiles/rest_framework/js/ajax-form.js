function replaceDocument(docString) {
  var doc = document.open("text/html");

  doc.write(docString);
  doc.close();

  if (window.djdt) {
    // If Django Debug Toolbar is available, reinitialize it so that
    // it can show updated panels from new `docString`.
    window.addEventListener("load", djdt.init);
  }
}

function doAjaxSubmit(e) {
  var form = $(this);
  var btn = $(this.clk);
  var method = (
    btn.data('method') ||
    form.data('method') ||
    form.attr('method') || 'GET'
  ).toUpperCase();

  if (method === 'GET') {
    // GET requests can always use standard form submits.
    return;
  }

  var contentType =
    form.find('input[data-override="content-type"]').val() ||
    form.find('select[data-override="content-type"] option:selected').text();
