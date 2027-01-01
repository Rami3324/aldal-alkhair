import { getStore } from "@netlify/blobs";
import type { Config, Context } from "@netlify/functions";

// One small immutable record per device per day. The key holds everything that is kept:
// v/<Riyadh day>/<country>_<source>_<n: first visit ever | r: returning>_<random>. No IP, no name, no page.
const SOURCES = ["google", "search", "social", "other", "direct"];
const day = (t = Date.now()) => new Date(t + 3 * 3600_000).toISOString().slice(0, 10);
type Sum = { n: number; fresh: number; c: Record<string, number>; s: Record<string, number> };

const sum = (keys: string[]): Sum => {
  const r: Sum = { n: 0, fresh: 0, c: {}, s: {} };
  for (const k of keys) {
    const [c, s, f] = k.split("/")[2].split("_");
    r.n++; if (f === "n") r.fresh++;
    r.c[c] = (r.c[c] ?? 0) + 1; r.s[s] = (r.s[s] ?? 0) + 1;
  }
  return r;
};

export default async (req: Request, context: Context) => {
  const live = context.deploy?.context === "production";
  const store = getStore({ name: live ? "visitors" : "visitors-test", consistency: "strong" });
  const noStore = { "cache-control": "no-store" };

  if (req.method === "POST") {
    if (req.headers.get("origin") !== new URL(req.url).origin) return new Response(null, { status: 403 });
    if (/bot|crawl|spider|slurp|headless|lighthouse|preview/i.test(req.headers.get("user-agent") ?? "bot")) return new Response(null, { status: 204 });
    const b = await req.json().catch(() => ({})) as { s?: string; n?: boolean };
    const s = SOURCES.includes(b?.s ?? "") ? b.s : "other";
    const code = context.geo?.country?.code ?? "";
    const c = /^[A-Z]{2}$/.test(code) ? code : "XX";
    await store.set(`v/${day()}/${c}_${s}_${b?.n === true ? "n" : "r"}_${crypto.randomUUID()}`, "1");
    return new Response(null, { status: 204, headers: noStore });
  }

  // Finished days never change, so their totals are saved once and not recounted.
  const today = day(), { directories } = await store.list({ prefix: "v/", directories: true });
  const days = await Promise.all(directories.map(async (d) => {
    const date = d.split("/")[1], saved = date < today ? await store.get(`sum/${date}`, { type: "json" }) as Sum | null : null;
    if (saved) return { date, ...saved };
    const t = sum((await store.list({ prefix: `v/${date}/` })).blobs.map((x) => x.key));
    if (date < today) await store.setJSON(`sum/${date}`, t);
    return { date, ...t };
  }));
  return Response.json({ today, days: days.sort((a, b) => a.date < b.date ? -1 : 1) }, { headers: noStore });
};

export const config: Config = {
  path: "/api/visitors",
  method: ["GET", "POST"],
  rateLimit: { action: "rate_limit", aggregateBy: ["ip", "domain"], windowSize: 60, windowLimit: 60 },
};
