// Pattern 4: obj.route({ method, url, handler }) — Route config object
// Covers: Fastify

// ============================================================
// Fastify — route config
// ============================================================
import Fastify from "fastify";

const fastify = Fastify({ logger: true });

// Basic route config
fastify.route({
  method: "GET",
  url: "/users",
  handler: getUsers,
});

fastify.route({
  method: "POST",
  url: "/users",
  handler: createUser,
});

fastify.route({
  method: "GET",
  url: "/users/:id",
  handler: getUser,
});

fastify.route({
  method: "PUT",
  url: "/users/:id",
  handler: updateUser,
});

fastify.route({
  method: "DELETE",
  url: "/users/:id",
  handler: deleteUser,
});

// Route config with schema validation
fastify.route({
  method: "POST",
  url: "/products",
  schema: {
    body: {
      type: "object",
      properties: {
        name: { type: "string" },
        price: { type: "number" },
      },
    },
    response: {
      200: {
        type: "object",
        properties: {
          id: { type: "number" },
          name: { type: "string" },
        },
      },
    },
  },
  handler: createProduct,
});

// Route config with preHandler hooks
fastify.route({
  method: "GET",
  url: "/admin/dashboard",
  preHandler: [authenticate, authorize],
  handler: getDashboard,
});

// Route config with inline handler
fastify.route({
  method: "GET",
  url: "/health",
  handler: async (request, reply) => {
    return { status: "ok" };
  },
});

// Multiple methods (array)
fastify.route({
  method: ["GET", "HEAD"],
  url: "/ping",
  handler: pingHandler,
});

// ============================================================
// Fastify — register with prefix (route groups)
// ============================================================

// Plugin with prefix
fastify.register(userRoutes, { prefix: "/api/v1" });
fastify.register(adminRoutes, { prefix: "/admin" });

async function userRoutes(fastify: any) {
  fastify.get("/users", getUsers);
  fastify.post("/users", createUser);
}

async function adminRoutes(fastify: any) {
  fastify.get("/dashboard", getDashboard);
}

// Handler function definitions
function getUsers(request: any, reply: any) {
  return [];
}

function createUser(request: any, reply: any) {
  return { id: 1 };
}

function getUser(request: any, reply: any) {
  return { id: request.params.id };
}

function updateUser(request: any, reply: any) {
  return { updated: true };
}

function deleteUser(request: any, reply: any) {
  return { deleted: true };
}

function createProduct(request: any, reply: any) {
  return { id: 1, name: "Product" };
}

function getDashboard(request: any, reply: any) {
  return { page: "dashboard" };
}

function pingHandler(request: any, reply: any) {
  return "pong";
}
