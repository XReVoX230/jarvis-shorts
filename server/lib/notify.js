// Telefona anlık bildirim (ntfy uygulaması). Bildirime dokununca panel açılır.
export async function notify(title, message, { jobId, priority = 3, tags = [], actions } = {}) {
  const topic = process.env.NTFY_TOPIC;
  if (!topic) return;
  const server = (process.env.NTFY_SERVER || 'https://ntfy.sh').replace(/\/$/, '');
  const click = (process.env.PUBLIC_URL || '').replace(/\/$/, '') + (jobId ? `/#job=${jobId}` : '/');
  try {
    await fetch(server, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic, title: /JARVIS/.test(title) ? title : `JARVIS · ${title}`, message, click, priority, tags, icon: (process.env.PUBLIC_URL || '').replace(/\/$/, '') + '/icon-192.png', ...(actions ? { actions } : {}) })
    });
  } catch (e) {
    console.warn('Bildirim gönderilemedi:', e.message);
  }
}
