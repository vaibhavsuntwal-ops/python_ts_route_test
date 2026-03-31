# Pattern 5: gRPC — file-suffix based
# Detection: file ends with _pb2_grpc.py + class ends with "Servicer"
# NOTE: This file should be named *_pb2_grpc.py for pattern to match

# ============================================================
# Auto-generated gRPC servicer (typical pb2_grpc.py output)
# ============================================================
import grpc


class UserServiceServicer:
    """The greeting service definition."""

    def GetUser(self, request, context):
        """Get a user by ID."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def ListUsers(self, request, context):
        """List all users."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def CreateUser(self, request, context):
        """Create a new user."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def UpdateUser(self, request, context):
        """Update an existing user."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def DeleteUser(self, request, context):
        """Delete a user."""
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")


class OrderServiceServicer:
    """Order service definition."""

    def GetOrder(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def ListOrders(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")

    def CreateOrder(self, request, context):
        context.set_code(grpc.StatusCode.UNIMPLEMENTED)
        context.set_details("Method not implemented!")
        raise NotImplementedError("Method not implemented!")


# ============================================================
# Server registration (how servicers are registered)
# ============================================================
def add_UserServiceServicer_to_server(servicer, server):
    from grpc import unary_unary_rpc_method_handler

    rpc_method_handlers = {
        "GetUser": unary_unary_rpc_method_handler(servicer.GetUser),
        "ListUsers": unary_unary_rpc_method_handler(servicer.ListUsers),
        "CreateUser": unary_unary_rpc_method_handler(servicer.CreateUser),
        "UpdateUser": unary_unary_rpc_method_handler(servicer.UpdateUser),
        "DeleteUser": unary_unary_rpc_method_handler(servicer.DeleteUser),
    }
    generic_handler = grpc.method_service_handler(
        "user.UserService", rpc_method_handlers
    )
    server.add_generic_rpc_handlers((generic_handler,))


def add_OrderServiceServicer_to_server(servicer, server):
    from grpc import unary_unary_rpc_method_handler

    rpc_method_handlers = {
        "GetOrder": unary_unary_rpc_method_handler(servicer.GetOrder),
        "ListOrders": unary_unary_rpc_method_handler(servicer.ListOrders),
        "CreateOrder": unary_unary_rpc_method_handler(servicer.CreateOrder),
    }
    generic_handler = grpc.method_service_handler(
        "order.OrderService", rpc_method_handlers
    )
    server.add_generic_rpc_handlers((generic_handler,))


# ============================================================
# Non-Servicer class — should NOT be extracted
# ============================================================
class UserServiceStub:
    """Client stub — not a servicer, should be ignored."""

    def __init__(self, channel):
        self.GetUser = channel.unary_unary("/user.UserService/GetUser")
        self.ListUsers = channel.unary_unary("/user.UserService/ListUsers")
