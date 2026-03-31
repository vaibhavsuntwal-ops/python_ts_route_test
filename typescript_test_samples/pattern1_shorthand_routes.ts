// Pattern 1: obj.method("/path", handler) — Shorthand HTTP methods
// Covers: Express.js, Fastify, Hono, Koa, Elysia, Restify

// ============================================================
// Express.js
// ============================================================
import express from "express";

const app = express();
const router = express.Router();

// Basic CRUD
app.get("/users", getUsers);
app.post("/users", createUser);
app.put("/users/:id", updateUser);
app.delete("/users/:id", deleteUser);
app.patch("/users/:id", patchUser);

// Arrow function handler
app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

// Middleware + handler (handler is last arg)
app.get("/admin/users", authMiddleware, adminOnly, getAdminUsers);

// Router-based
router.get("/items", getItems);
router.post("/items", createItem);
router.get("/items/:itemId", getItem);
router.delete("/items/:itemId", deleteItem);

// HEAD and OPTIONS
app.head("/ping", pingHandler);
app.options("/cors", corsHandler);

// ============================================================
// Fastify
// ============================================================
import Fastify from "fastify";

const fastify = Fastify();

fastify.get("/products", getProducts);
fastify.post("/products", createProduct);
fastify.put("/products/:id", updateProduct);
fastify.delete("/products/:id", deleteProduct);

// With options object
fastify.get("/products/:id", { preHandler: [auth] }, getProduct);

// ============================================================
// Hono
// ============================================================
import { Hono } from "hono";

const hono = new Hono();

hono.get("/posts", (c) => c.json([]));
hono.post("/posts", async (c) => {
  const body = await c.req.json();
  return c.json(body, 201);
});
hono.get("/posts/:id", (c) => {
  const id = c.req.param("id");
  return c.json({ id });
});
hono.delete("/posts/:id", (c) => c.json({ deleted: true }));

// ============================================================
// Koa (via koa-router)
// ============================================================
import Router from "koa-router";

const koaRouter = new Router();

koaRouter.get("/articles", listArticles);
koaRouter.post("/articles", createArticle);
koaRouter.get("/articles/:slug", getArticle);
koaRouter.put("/articles/:slug", updateArticle);
koaRouter.delete("/articles/:slug", deleteArticle);

// ============================================================
// Elysia
// ============================================================
import { Elysia } from "elysia";

const elysia = new Elysia();

elysia.get("/tasks", getTasks);
elysia.post("/tasks", createTask);
elysia.get("/tasks/:id", getTask);
elysia.put("/tasks/:id", updateTask);
elysia.delete("/tasks/:id", deleteTask);

// ============================================================
// Restify
// ============================================================
import restify from "restify";

const server = restify.createServer();

server.get("/orders", listOrders);
server.post("/orders", createOrder);
server.get("/orders/:orderId", getOrder);
server.put("/orders/:orderId", updateOrder);
server.del("/orders/:orderId", deleteOrder);

// ============================================================
// False positives — should NOT be captured as routes
// ============================================================
app.set("port", 3000);
app.listen(3000, () => console.log("running"));
app.use(express.json());
app.use(cors());
app.enable("trust proxy");
app.disable("x-powered-by");
console.log("hello");
const x = app.get("port"); // app.get with non-path string (no leading /)

// Handler function definitions (not routes)
function getUsers(req: any, res: any) {
  res.json([]);
}

function createUser(req: any, res: any) {
  res.json({ id: 1 });
}

function updateUser(req: any, res: any) {
  res.json({ updated: true });
}

function deleteUser(req: any, res: any) {
  res.json({ deleted: true });
}

function patchUser(req: any, res: any) {
  res.json({ patched: true });
}

function getAdminUsers(req: any, res: any) {
  res.json([]);
}

function pingHandler(req: any, res: any) {
  res.end();
}

function corsHandler(req: any, res: any) {
  res.end();
}
