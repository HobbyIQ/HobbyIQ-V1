// CF-FLIP-FUND (Drew, 2026-12-04). Profit-only buying — "make the hobby pay
// for the hobby". Mounted at /api/portfolio/flip-fund BEFORE /api/portfolio
// (same mount-order reason as /api/portfolio/erp).
//
//   GET  /api/portfolio/flip-fund         → { settings | null, summary | null }
//   PUT  /api/portfolio/flip-fund         → set up or change the rules
//   POST /api/portfolio/flip-fund/check   → { price } → fits / short by
//
// Session-gated only: every plan gets it (Drew, 2026-12-04: "every plan
// gets this if they want it in set up"). It is opt-in: nothing exists for
// a user until they turn it on (PUT), offered as a setup step.
// The summary is computed on every read from the user's own ledger,
// purchases and expenses; nothing but the settings is stored.

import { Router, Request, Response } from "express";
import { requireSession } from "../middleware/requireSession.js";
import { readUserDoc, writeUserDoc } from "../services/portfolioiq/portfolioStore.service.js";
import { listExpensesForUser } from "../repositories/portfolioExpenses.repository.js";
import {
  applySettingsPatch,
  checkBuy,
  computeFlipFund,
  type FlipFundSettings,
  type FlipFundSummary,
} from "../services/portfolioiq/flipFund.service.js";

const router = Router();
router.use(requireSession);

async function summaryFor(userId: string, settings: FlipFundSettings): Promise<FlipFundSummary> {
  const doc = await readUserDoc(userId);
  const expenses = await listExpensesForUser(userId, { from: settings.startDate });
  return computeFlipFund({
    settings,
    sales: (doc.ledger ?? []) as any[],
    purchases: (doc.purchases ?? []) as any[],
    expenses,
  });
}

router.get("/", async (req: Request, res: Response) => {
  try {
    const userId = req.user!.userId;
    const doc = await readUserDoc(userId);
    const settings = doc.flipFund;
    if (!settings) return res.json({ success: true, settings: null, summary: null });
    const summary = await summaryFor(userId, settings);
    res.json({ success: true, settings, summary });
  } catch (err: any) {
    console.error("[flipFund] GET failed:", err?.message ?? err);
    res.status(500).json({ success: false, error: "Failed to load Flip Fund" });
  }
});

router.put("/", async (req: Request, res: Response) => {
  try {
    const userId = req.user!.userId;
    const doc = await readUserDoc(userId);
    const result = applySettingsPatch(doc.flipFund, req.body ?? {}, new Date().toISOString());
    if (!result.ok) return res.status(400).json({ success: false, error: result.error });
    doc.flipFund = result.settings;
    await writeUserDoc(userId, doc);
    const summary = await summaryFor(userId, result.settings);
    res.json({ success: true, settings: result.settings, summary });
  } catch (err: any) {
    console.error("[flipFund] PUT failed:", err?.message ?? err);
    res.status(500).json({ success: false, error: "Failed to save Flip Fund" });
  }
});

router.post("/check", async (req: Request, res: Response) => {
  try {
    const userId = req.user!.userId;
    const price = Number(req.body?.price);
    if (!Number.isFinite(price) || price < 0) {
      return res.status(400).json({ success: false, error: "price must be a number >= 0" });
    }
    const doc = await readUserDoc(userId);
    if (!doc.flipFund || !doc.flipFund.enabled) {
      return res.status(409).json({ success: false, error: "Flip Fund is not set up" });
    }
    const summary = await summaryFor(userId, doc.flipFund);
    res.json({ success: true, check: checkBuy(summary, price), summary });
  } catch (err: any) {
    console.error("[flipFund] check failed:", err?.message ?? err);
    res.status(500).json({ success: false, error: "Failed to check buy" });
  }
});

export default router;
