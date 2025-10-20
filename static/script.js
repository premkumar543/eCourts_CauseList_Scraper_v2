const $ = id => document.getElementById(id);
$('fetch').addEventListener('click', async () => {
  $('status').innerText = 'Working... (this may take 10-40s)';
  const payload = {
    source: $('source').value,
    state: $('state').value,
    district: $('district').value,
    complex: $('complex').value,
    court: $('court').value,
    date: $('date').value
  };
  try {
    const res = await fetch('/download', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = 'cause_lists.zip'; document.body.appendChild(a); a.click(); a.remove();
      URL.revokeObjectURL(url);
      $('status').innerText = 'Download started.';
    } else {
      const txt = await res.json().catch(() => res.text());
      $('status').innerText = 'Error: ' + (txt.error || txt.message || JSON.stringify(txt));
    }
  } catch (e) {
    $('status').innerText = 'Network error: ' + e.message;
  }
});
