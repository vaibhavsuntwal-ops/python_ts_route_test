// Pattern 5: @Controller + @Method decorators — Class-based controllers
// Covers: NestJS

// ============================================================
// NestJS — Basic controller
// ============================================================
import { Controller, Get, Post, Put, Delete, Patch, Param, Body, Query } from "@nestjs/common";

@Controller("users")
export class UsersController {
  @Get()
  findAll() {
    return [];
  }

  @Get(":id")
  findOne(@Param("id") id: string) {
    return { id };
  }

  @Post()
  create(@Body() createUserDto: any) {
    return { id: 1, ...createUserDto };
  }

  @Put(":id")
  update(@Param("id") id: string, @Body() updateUserDto: any) {
    return { id, ...updateUserDto };
  }

  @Patch(":id")
  partialUpdate(@Param("id") id: string, @Body() patchDto: any) {
    return { id, ...patchDto };
  }

  @Delete(":id")
  remove(@Param("id") id: string) {
    return { deleted: true };
  }
}

// ============================================================
// NestJS — Controller with path prefix
// ============================================================
@Controller("api/v1/products")
export class ProductsController {
  @Get()
  findAll(@Query("category") category?: string) {
    return [];
  }

  @Get(":productId")
  findOne(@Param("productId") productId: string) {
    return { id: productId };
  }

  @Post()
  create(@Body() dto: any) {
    return { id: 1 };
  }
}

// ============================================================
// NestJS — Controller with leading slash
// ============================================================
@Controller("/admin")
export class AdminController {
  @Get("dashboard")
  getDashboard() {
    return { page: "dashboard" };
  }

  @Get("settings")
  getSettings() {
    return { page: "settings" };
  }

  @Post("settings")
  updateSettings(@Body() settings: any) {
    return { updated: true };
  }
}

// ============================================================
// NestJS — Multiple decorators on same method
// ============================================================
@Controller("orders")
export class OrdersController {
  @Get()
  findAll() {
    return [];
  }

  @Get(":orderId")
  findOne(@Param("orderId") orderId: string) {
    return { id: orderId };
  }

  @Post()
  create(@Body() dto: any) {
    return { id: 1 };
  }

  @Put(":orderId")
  update(@Param("orderId") orderId: string, @Body() dto: any) {
    return { id: orderId };
  }

  @Delete(":orderId")
  remove(@Param("orderId") orderId: string) {
    return { deleted: true };
  }
}

// ============================================================
// NestJS — Empty controller path (root)
// ============================================================
@Controller()
export class HealthController {
  @Get("health")
  check() {
    return { status: "ok" };
  }

  @Get("version")
  getVersion() {
    return { version: "1.0.0" };
  }
}
