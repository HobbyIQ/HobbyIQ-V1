// CF-FLIP-FUND (Drew, 2026-12-04). "Make the hobby pay for the hobby."
//
// Flip Fund runs a seller's card buying on profit alone. The seller sets a
// seed (card cash on hand) and a start date once. From that date on:
//
//   - each sale's COST goes back to the owner (costDestination "owner"),
//     or stays in the fund (costDestination "fund", the old reinvest-all
//     treatment),
//   - only PROFIT (net proceeds less cost) adds to buying power,
//   - card purchases and operating expenses since the start date come out
//     of buying power,
//   - with lockNewMoney on, nothing else can top the fund up: a buy the
//     fund cannot cover is reported short, never silently funded.
//
//   buyingPower = seed
//               + Σ (sales on/after start) (owner ? realizedProfitLoss : netProceeds)
//               − Σ (purchases on/after start) totalCost
//               − Σ (expenses on/after start) amount
//
// This file is PURE: no Cosmos, no clock unless passed in. The route reads
// the user doc + expenses and hands them here, so every surface (iOS, the
// seller MCP, the JTBC connector) can read ONE number. Spec:
// "Flip Fund — HobbyIQ Feature Spec" (Drew, 2026-12-04), Phase 1.
//
// What this deliberately does NOT do (later phases):
//   - stage detection / coaching checkpoints (Phase 3)
//   - wait list, fee warning in the label flow (Phase 2)
//
// Late costs: a sale whose fees have not fully posted (needsReconciliation)
// is still counted at its current numbers — the honest "as of now" figure —
// and reported in `salesAwaitingFees` so the surface can say the number may
// still drop. The Renteria case (2026-12-04): a $250 private sale was
// break-even until a $15 goods-and-services fee posted.

export type FlipFundCostDestination = "owner" | "fund";

export interface FlipFundRuleChange {
  /** ISO timestamp the change was made. */
  at: string;
  /** Human-readable description, e.g. "costDestination fund → owner". */
  change: string;
}

export interface FlipFundSettings {
  enabled: boolean;
  /** Card cash on hand at the start date, dollars, >= 0. */
  seed: number;
  /** YYYY-MM-DD. Sales, purchases and expenses on or after it count. */
  startDate: string;
  costDestination: FlipFundCostDestination;
  lockNewMoney: boolean;
  ruleHistory: FlipFundRuleChange[];
  createdAt: string;
  updatedAt: string;
}

/** The slice of a ledger (sale) entry Flip Fund reads. */
export interface FlipFundSaleInput {
  id: string;
  soldAt: string;
  cardTitle?: string;
  grossProceeds: number;
  netProceeds: number;
  costBasisSold: number;
  realizedProfitLoss: number;
  needsReconciliation?: boolean;
  dismissedAt?: string | null;
}

/** The slice of a purchase entry Flip Fund reads. */
export interface FlipFundPurchaseInput {
  id: string;
  purchaseDate: string;
  totalCost: number;
}

/** The slice of an expense entry Flip Fund reads. */
export interface FlipFundExpenseInput {
  id: string;
  date: string;
  amount: number;
}

export interface FlipFundSummary {
  enabled: boolean;
  seed: number;
  startDate: string;
  costDestination: FlipFundCostDestination;
  lockNewMoney: boolean;
  /** What the seller can spend on cards right now. Can go negative. */
  buyingPower: number;
  /** Σ realized profit/loss on sales since the start date. */
  profitSinceStart: number;
  /** Σ cost returned to the owner (0 when costDestination is "fund"). */
  costBackToOwner: number;
  /** Σ card purchases + operating expenses since the start date. */
  spendSinceStart: number;
  salesSinceStart: number;
  lossSalesSinceStart: number;
  /** Sales whose fees have not fully posted; buyingPower may still drop. */
  salesAwaitingFees: number;
  /** True once buying power is above the seed: the fund pays for itself. */
  selfFunding: boolean;
}

export interface FlipFundBuyCheck {
  price: number;
  fits: boolean;
  /** Dollars the fund is short by (0 when it fits). */
  shortBy: number;
  buyingPowerAfter: number;
  /** Plain-words line for any surface. */
  message: string;
}

const ISO_DAY = /^\d{4}-\d{2}-\d{2}$/;

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

function num(v: unknown): number {
  const n = Number(v);
  return Number.isFinite(n) ? n : 0;
}

/** YYYY-MM-DD of an ISO timestamp or date; "" when unparseable. */
export function dayOf(value: string | undefined | null): string {
  if (!value) return "";
  const s = String(value).trim();
  if (ISO_DAY.test(s.slice(0, 10))) return s.slice(0, 10);
  const t = Date.parse(s);
  return Number.isFinite(t) ? new Date(t).toISOString().slice(0, 10) : "";
}

function onOrAfter(value: string | undefined | null, startDate: string): boolean {
  const d = dayOf(value);
  return d !== "" && d >= startDate;
}

export function computeFlipFund(input: {
  settings: FlipFundSettings;
  sales: ReadonlyArray<FlipFundSaleInput>;
  purchases: ReadonlyArray<FlipFundPurchaseInput>;
  expenses: ReadonlyArray<FlipFundExpenseInput>;
}): FlipFundSummary {
  const { settings } = input;
  const start = settings.startDate;
  const toOwner = settings.costDestination === "owner";

  let profit = 0;
  let net = 0;
  let costBack = 0;
  let salesCount = 0;
  let lossCount = 0;
  let awaitingFees = 0;

  for (const s of input.sales) {
    if (s.dismissedAt) continue;
    if (!onOrAfter(s.soldAt, start)) continue;
    const p = num(s.realizedProfitLoss);
    profit += p;
    net += num(s.netProceeds);
    costBack += num(s.costBasisSold);
    salesCount += 1;
    if (p < 0) lossCount += 1;
    if (s.needsReconciliation) awaitingFees += 1;
  }

  let spend = 0;
  for (const p of input.purchases) {
    if (onOrAfter(p.purchaseDate, start)) spend += num(p.totalCost);
  }
  for (const e of input.expenses) {
    if (onOrAfter(e.date, start)) spend += num(e.amount);
  }

  const inflow = toOwner ? profit : net;
  const buyingPower = round2(num(settings.seed) + inflow - spend);

  return {
    enabled: settings.enabled,
    seed: round2(num(settings.seed)),
    startDate: start,
    costDestination: settings.costDestination,
    lockNewMoney: settings.lockNewMoney,
    buyingPower,
    profitSinceStart: round2(profit),
    costBackToOwner: toOwner ? round2(costBack) : 0,
    spendSinceStart: round2(spend),
    salesSinceStart: salesCount,
    lossSalesSinceStart: lossCount,
    salesAwaitingFees: awaitingFees,
    selfFunding: buyingPower > round2(num(settings.seed)),
  };
}

function money(n: number): string {
  const sign = n < 0 ? "-" : "";
  return `${sign}$${Math.abs(n).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ",")}`;
}

export function checkBuy(summary: FlipFundSummary, price: number): FlipFundBuyCheck {
  const p = round2(Math.max(0, num(price)));
  const after = round2(summary.buyingPower - p);
  const fits = after >= 0;
  const shortBy = fits ? 0 : round2(-after);
  const message = fits
    ? `Fits your Flip Fund: ${money(after)} left after this buy.`
    : summary.lockNewMoney
      ? `Short by ${money(shortBy)}. No New Money is on, so this one waits until profit catches up.`
      : `Short by ${money(shortBy)}. Covering it means new money in, not profit.`;
  return { price: p, fits, shortBy, buyingPowerAfter: after, message };
}

// ─── Settings validation ────────────────────────────────────────────────────

export interface FlipFundSettingsPatch {
  enabled?: unknown;
  seed?: unknown;
  startDate?: unknown;
  costDestination?: unknown;
  lockNewMoney?: unknown;
}

export type FlipFundValidation =
  | { ok: true; settings: FlipFundSettings }
  | { ok: false; error: string };

/**
 * Apply a patch to existing settings (or create them). Every change to a
 * money rule is appended to ruleHistory with its timestamp, so old sales
 * are never silently re-read under a new rule's meaning.
 */
export function applySettingsPatch(
  existing: FlipFundSettings | undefined,
  patch: FlipFundSettingsPatch,
  nowIso: string,
): FlipFundValidation {
  const today = nowIso.slice(0, 10);
  const base: FlipFundSettings = existing ?? {
    enabled: true,
    seed: 0,
    startDate: today,
    costDestination: "owner",
    lockNewMoney: true,
    ruleHistory: [],
    createdAt: nowIso,
    updatedAt: nowIso,
  };
  const next: FlipFundSettings = { ...base, ruleHistory: [...base.ruleHistory] };
  const changes: string[] = [];

  if (patch.seed !== undefined) {
    const seed = Number(patch.seed);
    if (!Number.isFinite(seed) || seed < 0) {
      return { ok: false, error: "seed must be a number >= 0" };
    }
    const v = round2(seed);
    if (v !== base.seed) changes.push(`seed ${base.seed} → ${v}`);
    next.seed = v;
  }
  if (patch.startDate !== undefined) {
    const d = String(patch.startDate).trim();
    if (!ISO_DAY.test(d) || !Number.isFinite(Date.parse(d))) {
      return { ok: false, error: "startDate must be YYYY-MM-DD" };
    }
    if (d !== base.startDate) changes.push(`startDate ${base.startDate} → ${d}`);
    next.startDate = d;
  }
  if (patch.costDestination !== undefined) {
    if (patch.costDestination !== "owner" && patch.costDestination !== "fund") {
      return { ok: false, error: "costDestination must be \"owner\" or \"fund\"" };
    }
    if (patch.costDestination !== base.costDestination) {
      changes.push(`costDestination ${base.costDestination} → ${patch.costDestination}`);
    }
    next.costDestination = patch.costDestination;
  }
  if (patch.lockNewMoney !== undefined) {
    if (typeof patch.lockNewMoney !== "boolean") {
      return { ok: false, error: "lockNewMoney must be true or false" };
    }
    if (patch.lockNewMoney !== base.lockNewMoney) {
      changes.push(`lockNewMoney ${base.lockNewMoney} → ${patch.lockNewMoney}`);
    }
    next.lockNewMoney = patch.lockNewMoney;
  }
  if (patch.enabled !== undefined) {
    if (typeof patch.enabled !== "boolean") {
      return { ok: false, error: "enabled must be true or false" };
    }
    if (patch.enabled !== base.enabled) changes.push(`enabled ${base.enabled} → ${patch.enabled}`);
    next.enabled = patch.enabled;
  }

  if (!existing) {
    next.ruleHistory.push({
      at: nowIso,
      change: `Flip Fund on: seed ${next.seed}, start ${next.startDate}, cost to ${next.costDestination}, lock ${next.lockNewMoney}`,
    });
  } else {
    for (const c of changes) next.ruleHistory.push({ at: nowIso, change: c });
  }
  next.updatedAt = nowIso;
  return { ok: true, settings: next };
}
