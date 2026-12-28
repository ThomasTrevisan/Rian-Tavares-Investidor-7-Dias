// Cloudflare Pages Function: teste A/B do upsell do Rian LATAM (/plan-de-libertad/), desde 27/12/2026.
// A pagina grava em visits: /plan-de-libertad#up-1pago (viu), -oferta (botao apareceu), -clique (tocou no bloco da Hotmart).
// A outra versao grava #up-12x. Devolve so contagens e horas, nenhum dado pessoal.
// Uso: /api/ab-upsell-latam?key=... (opcional ?de=AAAA-MM-DD&ate=AAAA-MM-DD, horario de Brasilia; ?teste=1 mostra so conferencias)
const KEY_DEFAULT = "ab-rian-latam-7c31e9";
export async function onRequestGet({ request, env }) {
  if ((new URL(request.url).searchParams.get("key") || "") !== (env.PANEL_KEY_AB_LATAM || KEY_DEFAULT)) return json({ erro: "chave invalida" }, 401);
  if (!env.DB) return json({ erro: "banco indisponivel" }, 500);
  const u = new URL(request.url), dia = /^\d{4}-\d{2}-\d{2}$/;
  const d = u.searchParams.get("de") || "", a = u.searchParams.get("ate") || "";
  const de = dia.test(d) ? d + "T03:00:00" : "2000-01-01";
  const ate = dia.test(a) ? new Date(Date.parse(a + "T03:00:00Z") + 86400000).toISOString().slice(0, 19) : "2999-01-01";
  const op = u.searchParams.get("teste") ? "=" : "<>";
  const onde = " FROM visits WHERE page LIKE ? AND COALESCE(utm_source,'') " + op + " 'teste-claude' AND created_at >= ? AND created_at < ?";
  // 28/12/2026: ?pagina=downsell le a pagina do downsell de US$ 88 (#vista, #oferta, #clique)
  const ds = u.searchParams.get("pagina") === "downsell";
  const pg = ds ? "/plan-de-libertad-especial#%" : "/plan-de-libertad#up-%", pgC = ds ? "/plan-de-libertad-especial#%clique" : "/plan-de-libertad#up-%-clique";
  try {
    const t = await env.DB.prepare("SELECT page, COUNT(DISTINCT ref) AS pessoas" + onde + " GROUP BY page").bind(pg, de, ate).all();
    const c = await env.DB.prepare("SELECT datetime(created_at,'-3 hours') AS hora_brasilia, page" + onde + " ORDER BY created_at DESC LIMIT 200").bind(pgC, de, ate).all();
    return json({ atualizado: new Date().toISOString(), totais: t.results || [], cliques: c.results || [] }, 200);
  } catch (e) { return json({ erro: "falha na leitura" }, 500); }
}
function json(o, st) {
  return new Response(JSON.stringify(o), { status: st || 200, headers: { "Content-Type": "application/json", "Cache-Control": "no-store" } });
}
