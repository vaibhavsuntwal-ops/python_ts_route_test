// Pattern 3: obj.route("/path").method(handler) — Express route chaining
// Covers: Express.js

// ============================================================
// Express.js — app.route()
// ============================================================
import express from "express";

const app = express();
const router = express.Router();

// Basic chaining — multiple methods on one path
app.route("/users")
  .get(getUsers)
  .post(createUser);

// Chaining with path params
app.route("/users/:id")
  .get(getUser)
  .put(updateUser)
  .delete(deleteUser);

// Router-based chaining
router.route("/items")
  .get(listItems)
  .post(createItem);

router.route("/items/:itemId")
  .get(getItem)
  .put(updateItem)
  .patch(patchItem)
  .delete(deleteItem);

// Single method chain
app.route("/health")
  .get(healthCheck);

// Chaining with inline arrow handlers
app.route("/status")
  .get((req, res) => {
    res.json({ status: "ok" });
  })
  .post((req, res) => {
    res.json({ updated: true });
  });

// Chaining with all CRUD methods
app.route("/products/:productId")
  .get(getProduct)
  .post(createProduct)
  .put(updateProduct)
  .patch(patchProduct)
  .delete(deleteProduct);

// ============================================================
// Edge cases
// ============================================================

// Multiple path params
router.route("/shops/:shopId/reviews/:reviewId")
  .get(getReview)
  .put(updateReview)
  .delete(deleteReview);

// Handler function definitions
function getUsers(req: any, res: any) {
  res.json([]);
}

function createUser(req: any, res: any) {
  res.json({ id: 1 });
}

function getUser(req: any, res: any) {
  res.json({ id: req.params.id });
}

function updateUser(req: any, res: any) {
  res.json({ updated: true });
}

function deleteUser(req: any, res: any) {
  res.json({ deleted: true });
}

function listItems(req: any, res: any) {
  res.json([]);
}

function createItem(req: any, res: any) {
  res.json({ id: 1 });
}

function getItem(req: any, res: any) {
  res.json({ id: req.params.itemId });
}

function updateItem(req: any, res: any) {
  res.json({ updated: true });
}

function patchItem(req: any, res: any) {
  res.json({ patched: true });
}

function deleteItem(req: any, res: any) {
  res.json({ deleted: true });
}

function healthCheck(req: any, res: any) {
  res.json({ status: "healthy" });
}
