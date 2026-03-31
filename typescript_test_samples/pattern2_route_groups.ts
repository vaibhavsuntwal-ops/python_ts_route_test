// Pattern 2: obj.use("/prefix", router) — Route grouping / middleware mounting
// Covers: Express.js, Koa

// ============================================================
// Express.js — app.use("/prefix", router)
// ============================================================
import express from "express";

const app = express();
const userRouter = express.Router();
const adminRouter = express.Router();
const apiRouter = express.Router();

// Router with routes
userRouter.get("/", listUsers);
userRouter.get("/:id", getUser);
userRouter.post("/", createUser);

adminRouter.get("/dashboard", getDashboard);
adminRouter.get("/settings", getSettings);

// Mount routers with prefix
app.use("/api/v1/users", userRouter);
app.use("/admin", adminRouter);
app.use("/api", apiRouter);

// Nested mounting
apiRouter.use("/v2/items", itemRouter);

// Mount with require
app.use("/auth", require("./routes/auth"));

// ============================================================
// Express.js — Fastify-style register (for comparison)
// ============================================================
import Fastify from "fastify";

const fastify = Fastify();

// Fastify register groups (already supported, should NOT duplicate)
fastify.register(userPlugin, { prefix: "/api/users" });
fastify.register(adminPlugin, { prefix: "/admin" });

// ============================================================
// Koa — router prefix mounting
// ============================================================
import Router from "koa-router";
import Koa from "koa";

const koaApp = new Koa();
const koaRouter = new Router();
const nestedRouter = new Router();

nestedRouter.get("/", listItems);
nestedRouter.get("/:id", getItem);

// Koa mount via app.use
koaApp.use(koaRouter.routes());

// ============================================================
// False positives — should NOT be captured as route groups
// ============================================================
app.use(express.json());               // middleware, no prefix
app.use(cors());                        // middleware, no prefix
app.use(morgan("dev"));                 // middleware, no prefix
app.use((req, res, next) => next());    // inline middleware, no prefix
app.use(express.static("public"));      // static files, no prefix

// Handler function definitions
function listUsers(req: any, res: any) {
  res.json([]);
}

function getUser(req: any, res: any) {
  res.json({ id: req.params.id });
}

function createUser(req: any, res: any) {
  res.json({ id: 1 });
}

function getDashboard(req: any, res: any) {
  res.json({ page: "dashboard" });
}

function getSettings(req: any, res: any) {
  res.json({ page: "settings" });
}
