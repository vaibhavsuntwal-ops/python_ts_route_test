// Pattern 7: Routes config array — Route configuration objects
// Covers: Angular

// ============================================================
// Angular — Basic route config
// ============================================================
import { Routes } from "@angular/router";
import { HomeComponent } from "./home.component";
import { AboutComponent } from "./about.component";
import { UsersComponent } from "./users.component";
import { UserDetailComponent } from "./user-detail.component";

export const routes: Routes = [
  { path: "", component: HomeComponent },
  { path: "about", component: AboutComponent },
  { path: "users", component: UsersComponent },
  { path: "users/:id", component: UserDetailComponent },
  { path: "products", component: ProductsComponent },
  { path: "products/:productId", component: ProductDetailComponent },
];

// ============================================================
// Angular — Nested routes with children
// ============================================================
export const adminRoutes: Routes = [
  {
    path: "admin",
    component: AdminLayoutComponent,
    children: [
      { path: "", redirectTo: "dashboard", pathMatch: "full" },
      { path: "dashboard", component: DashboardComponent },
      { path: "settings", component: SettingsComponent },
      { path: "users", component: AdminUsersComponent },
      { path: "users/:id", component: AdminUserDetailComponent },
    ],
  },
];

// ============================================================
// Angular — Lazy loaded routes
// ============================================================
export const appRoutes: Routes = [
  { path: "", component: HomeComponent },
  {
    path: "shop",
    loadChildren: () => import("./shop/shop.module").then((m) => m.ShopModule),
  },
  {
    path: "auth",
    loadChildren: () => import("./auth/auth.module").then((m) => m.AuthModule),
  },
  { path: "**", component: NotFoundComponent },
];

// ============================================================
// Angular — Route with guards and resolvers
// ============================================================
export const protectedRoutes: Routes = [
  {
    path: "profile",
    component: ProfileComponent,
    canActivate: [AuthGuard],
  },
  {
    path: "orders",
    component: OrdersComponent,
    canActivate: [AuthGuard],
    resolve: { orders: OrdersResolver },
  },
  {
    path: "orders/:orderId",
    component: OrderDetailComponent,
    canActivate: [AuthGuard],
  },
];
