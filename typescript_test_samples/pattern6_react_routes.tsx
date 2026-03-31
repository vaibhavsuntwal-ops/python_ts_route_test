// Pattern 6: <Route path="..." /> — JSX route components
// Covers: React Router

// ============================================================
// React Router v6 — Basic routes
// ============================================================
import { BrowserRouter, Routes, Route, Outlet } from "react-router-dom";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/users" element={<Users />} />
        <Route path="/users/:id" element={<UserDetail />} />
        <Route path="/products" element={<Products />} />
        <Route path="/products/:productId" element={<ProductDetail />} />
      </Routes>
    </BrowserRouter>
  );
}

// ============================================================
// React Router v6 — Nested routes
// ============================================================
function Dashboard() {
  return (
    <Routes>
      <Route path="/dashboard" element={<DashboardLayout />}>
        <Route index element={<DashboardHome />} />
        <Route path="settings" element={<Settings />} />
        <Route path="profile" element={<Profile />} />
        <Route path="analytics" element={<Analytics />} />
      </Route>
    </Routes>
  );
}

// ============================================================
// React Router v6 — Catch-all and wildcard
// ============================================================
function AppRoutes() {
  return (
    <Routes>
      <Route path="/docs/*" element={<DocsLayout />} />
      <Route path="/blog/:slug" element={<BlogPost />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  );
}

// ============================================================
// React Router v6 — createBrowserRouter (object config)
// ============================================================
import { createBrowserRouter } from "react-router-dom";

const router = createBrowserRouter([
  {
    path: "/",
    element: <Root />,
    children: [
      { path: "contacts/:contactId", element: <Contact /> },
      { path: "settings", element: <Settings /> },
    ],
  },
]);

// Component definitions
function Home() { return <div>Home</div>; }
function About() { return <div>About</div>; }
function Users() { return <div>Users</div>; }
function UserDetail() { return <div>User Detail</div>; }
function Products() { return <div>Products</div>; }
function ProductDetail() { return <div>Product Detail</div>; }
function DashboardLayout() { return <div><Outlet /></div>; }
function DashboardHome() { return <div>Dashboard</div>; }
function Settings() { return <div>Settings</div>; }
function Profile() { return <div>Profile</div>; }
function Analytics() { return <div>Analytics</div>; }
function DocsLayout() { return <div>Docs</div>; }
function BlogPost() { return <div>Blog</div>; }
function NotFound() { return <div>404</div>; }
function Root() { return <div><Outlet /></div>; }
function Contact() { return <div>Contact</div>; }
