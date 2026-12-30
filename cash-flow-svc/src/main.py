from concurrent import futures
import grpc

from cash_flow_svc.infrastructure.database import DatabaseManager
from cash_flow_svc.presentation.grpc_service import (
    AccountGrpcController,
    CategoryGrpcController,  # ajuste o nome se for diferente
)
from common_lib import account_pb2_grpc, category_pb2_grpc


def serve() -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    db = DatabaseManager()

    # Registering services to the server

    account_controller = AccountGrpcController(session_scope=db.session_scope)
    account_pb2_grpc.add_AccountServiceServicer_to_server(
        account_controller, server
    )

    category_controller = CategoryGrpcController(session_scope=db.session_scope)
    category_pb2_grpc.add_CategoryServiceServicer_to_server(
        category_controller, server
    )

    server.add_insecure_port("[::]:50051")
    print("gRPC server started on port 50051")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    print("Hi gRPC!")
    serve()
