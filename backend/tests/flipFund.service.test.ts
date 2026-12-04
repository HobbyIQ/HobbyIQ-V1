// CF-FLIP-FUND (Drew, 2026-12-04): the buying-power number. Cases come from
// JTBC's own books — the Renteria sale is the one that turned break-even
// into a loss when a goods-and-services fee posted.

import { describe, expect, it } from "vitest";
import {
  applySettingsPatch,
  checkBuy,
  computeFlipFund,
  dayOf,
  type FlipFundSettings,
} from "../src/services/portfolioiq/flipFund.service.js";

const NOW = "2026-12-04T19:45:00.000Z";

function settings(over: Partial<FlipFundSettings> = {}): FlipFundSettings {
  return {
    enabled: true,
    seed: 3454.89, // card money just before the Renteria sale
    startDate: "2026-12-04",
    costDestination: "owner",
    lockNewMoney: true,
    ruleHistory: [],
    createdAt: NOW,
    updatedAt: NOW,
    ...over,
  };
}

// $250 private sale, $15 G&S fee + $6.81 label, cost $240.58.
const renteria = {
  id: "s-renteria",
  soldAt: "2026-12-04T19:37:00.000Z",
  cardTitle: "2026 Bowman Chrome Francisco Renteria 1st Auto Refractor /499",
  grossProceeds: 250,
  netProceeds: 228.19,
  costBasisSold: 240.58,
  realizedProfitLoss: -12.39,
};

describe("computeFlipFund", () => {
  it("adds only profit to buying power and returns cost to the owner", () => {
    const s = computeFlipFund({ settings: settings(), sales: [renteria], purchases: [], expenses: [] });
    expect(s.buyingPower).toBe(3442.5); // 3454.89 − 12.39
    expect(s.profitSinceStart).toBe(-12.39);
    expect(s.costBackToOwner).toBe(240.58);
    expect(s.lossSalesSinceStart).toBe(1);
    expect(s.selfFunding).toBe(false);
  });

  it("costDestination fund keeps the whole net in the fund (the old rule)", () => {
    const s = computeFlipFund({
      settings: settings({ costDestination: "fund" }),
      sales: [renteria],
      purchases: [],
      expenses: [],
    });
    expect(s.buyingPower).toBe(3683.08); // 3454.89 + 228.19
    expect(s.costBackToOwner).toBe(0);
  });

  it("ignores sales, buys and expenses before the start date", () => {
    const s = computeFlipFund({
      settings: settings(),
      sales: [{ ...renteria, id: "old", soldAt: "2026-12-03T23:59:00.000Z" }],
      purchases: [{ id: "p-old", purchaseDate: "2026-11-27T00:00:00.000Z", totalCost: 86 }],
      expenses: [{ id: "e-old", date: "2026-12-01", amount: 40 }],
    });
    expect(s.buyingPower).toBe(3454.89);
    expect(s.salesSinceStart).toBe(0);
    expect(s.spendSinceStart).toBe(0);
  });

  it("takes purchases and expenses since the start out of buying power", () => {
    const s = computeFlipFund({
      settings: settings(),
      sales: [],
      purchases: [{ id: "p1", purchaseDate: "2026-12-05T10:00:00.000Z", totalCost: 400 }],
      expenses: [{ id: "e1", date: "2026-12-06", amount: 25 }],
    });
    expect(s.spendSinceStart).toBe(425);
    expect(s.buyingPower).toBe(3029.89);
  });

  it("skips dismissed sales and counts sales still waiting on fees", () => {
    const s = computeFlipFund({
      settings: settings(),
      sales: [
        { ...renteria, id: "d", dismissedAt: "2026-12-04T20:00:00.000Z" },
        { ...renteria, id: "w", realizedProfitLoss: 2.61, netProceeds: 243.19, needsReconciliation: true },
      ],
      purchases: [],
      expenses: [],
    });
    expect(s.salesSinceStart).toBe(1);
    expect(s.salesAwaitingFees).toBe(1);
    expect(s.buyingPower).toBe(3457.5);
    expect(s.selfFunding).toBe(true);
  });
});

describe("checkBuy", () => {
  const summary = computeFlipFund({ settings: settings({ seed: 500 }), sales: [], purchases: [], expenses: [] });

  it("fits when buying power covers the price", () => {
    const c = checkBuy(summary, 400);
    expect(c.fits).toBe(true);
    expect(c.buyingPowerAfter).toBe(100);
    expect(c.message).toContain("$100.00 left");
  });

  it("reports short-by and the lock when it does not fit", () => {
    const c = checkBuy(summary, 649.99);
    expect(c.fits).toBe(false);
    expect(c.shortBy).toBe(149.99);
    expect(c.message).toContain("No New Money is on");
  });
});

describe("applySettingsPatch", () => {
  it("creates settings with owner + lock defaults and a first history line", () => {
    const r = applySettingsPatch(undefined, { seed: 3214.31 }, NOW);
    expect(r.ok).toBe(true);
    if (!r.ok) return;
    expect(r.settings.startDate).toBe("2026-12-04");
    expect(r.settings.costDestination).toBe("owner");
    expect(r.settings.lockNewMoney).toBe(true);
    expect(r.settings.ruleHistory).toHaveLength(1);
  });

  it("records each rule change with its date", () => {
    const r = applySettingsPatch(settings(), { costDestination: "fund", lockNewMoney: false }, "2026-12-10T00:00:00.000Z");
    expect(r.ok && r.settings.ruleHistory.map((h) => h.change)).toEqual([
      "costDestination owner → fund",
      "lockNewMoney true → false",
    ]);
  });

  it("rejects bad input", () => {
    expect(applySettingsPatch(undefined, { seed: -1 }, NOW).ok).toBe(false);
    expect(applySettingsPatch(undefined, { startDate: "12/4/26" }, NOW).ok).toBe(false);
    expect(applySettingsPatch(undefined, { costDestination: "me" }, NOW).ok).toBe(false);
    expect(applySettingsPatch(undefined, { lockNewMoney: "yes" }, NOW).ok).toBe(false);
  });
});

describe("dayOf", () => {
  it("reads ISO timestamps and plain dates", () => {
    expect(dayOf("2026-12-04T19:37:00.000Z")).toBe("2026-12-04");
    expect(dayOf("2026-12-04")).toBe("2026-12-04");
    expect(dayOf("not a date")).toBe("");
    expect(dayOf(undefined)).toBe("");
  });
});
