// CF-FLIP-FUND (Drew, 2026-12-04): /api/portfolio/flip-fund route coverage.

import { beforeAll, beforeEach, describe, expect, it, vi } from "vitest";
import request from "supertest";

process.env.NODE_ENV = "test";
process.env.COMPIQ_CORPUS_DISABLED = "1";

let currentUser: any = null;

vi.mock("../src/services/authService.js", async (importActual) => {
  const actual = (await importActual()) as Record<string, unknown>;
  return { ...actual, getUserBySession: vi.fn(async () => currentUser) };
});

let app: any;
let store: any;
beforeAll(async () => {
  app = (await import("../src/app")).default;
  store = await import("../src/services/portfolioiq/portfolioStore.service.js");
});

let n = 0;
beforeEach(() => {
  n += 1;
  currentUser = { userId: `ff-user-${n}`, email: "u@t", plan: "free", createdAt: "2026-01-01T00:00:00Z" };
});

describe("Flip Fund routes", () => {
  it("401 without a session", async () => {
    currentUser = null;
    const r = await request(app).get("/api/portfolio/flip-fund");
    expect(r.status).toBe(401);
  });

  it("GET returns nulls before setup", async () => {
    const r = await request(app).get("/api/portfolio/flip-fund").set("x-session-id", "s");
    expect(r.status).toBe(200);
    expect(r.body.settings).toBeNull();
    expect(r.body.summary).toBeNull();
  });

  it("PUT sets it up and GET computes buying power from the ledger", async () => {
    const userId = currentUser.userId;
    const doc = await store.readUserDoc(userId);
    doc.ledger = [
      {
        id: "s1", userId, holdingId: "h1", playerName: "Francisco Renteria", cardTitle: "Renteria",
        quantitySold: 1, unitSalePrice: 250, grossProceeds: 250, fees: 15, tax: 0, shipping: 6.81,
        netProceeds: 228.19, costBasisSold: 240.58, realizedProfitLoss: -12.39, realizedProfitLossPct: -5.15,
        soldAt: new Date().toISOString(),
      },
    ];
    await store.writeUserDoc(userId, doc);

    const put = await request(app)
      .put("/api/portfolio/flip-fund")
      .set("x-session-id", "s")
      .send({ seed: 1000 });
    expect(put.status).toBe(200);
    expect(put.body.settings.costDestination).toBe("owner");
    expect(put.body.summary.buyingPower).toBe(987.61);
    expect(put.body.summary.costBackToOwner).toBe(240.58);

    const get = await request(app).get("/api/portfolio/flip-fund").set("x-session-id", "s");
    expect(get.body.summary.buyingPower).toBe(987.61);
  });

  it("PUT rejects a bad seed", async () => {
    const r = await request(app).put("/api/portfolio/flip-fund").set("x-session-id", "s").send({ seed: "lots" });
    expect(r.status).toBe(400);
  });

  it("check says short when the fund can't cover a buy", async () => {
    await request(app).put("/api/portfolio/flip-fund").set("x-session-id", "s").send({ seed: 500 });
    const r = await request(app).post("/api/portfolio/flip-fund/check").set("x-session-id", "s").send({ price: 649.99 });
    expect(r.status).toBe(200);
    expect(r.body.check.fits).toBe(false);
    expect(r.body.check.shortBy).toBe(149.99);
  });

  it("check 409s before setup", async () => {
    const r = await request(app).post("/api/portfolio/flip-fund/check").set("x-session-id", "s").send({ price: 10 });
    expect(r.status).toBe(409);
  });
});
