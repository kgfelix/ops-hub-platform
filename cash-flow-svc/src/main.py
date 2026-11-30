from concurrent import futures
import grpc

from cash_flow_svc.infrastructure.database import DatabaseManager
from cash_flow_svc.presentation.grpc_service import CashFlowGrpcController
from common_lib import account_pb2_grpc

def serve() -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    db = DatabaseManager("sqlite:///cash_flow.db")
    controller = CashFlowGrpcController(session_scope=db.session_scope)
    account_pb2_grpc.add_AccountServiceServicer_to_server(controller, server)

    server.add_insecure_port("[::]:50051")
    print("gRPC server started on port 50051")
    server.start()
    server.wait_for_termination()

if __name__ == "__main__":
    print("Hi main!")
    serve()
