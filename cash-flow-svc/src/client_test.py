import grpc
from common_lib import account_pb2_grpc, account_pb2_grpc, account_pb2


def run() -> None:
    target = "localhost:50051"

    # Opens the channel and ensures it is closed at the end of the `with` block
    with grpc.insecure_channel(target) as channel:
        stub = account_pb2_grpc.AccountServiceStub(channel)
        request = account_pb2.CreateAccountRequest(
            company=1,
            name="Caixa",
            balance=1500.0
        )

        try:
            response = stub.CreateAccount(request, timeout=5.0)
            print('Response:')
            print(f'    status: {response.status}')
            print(f'    id:     {response.id}')
            print(f'    error:  {response.error}')
        except grpc.RpcError as e:
            print(f'gRPC Error: [{e.code}]:  {e.details()}')

if __name__ == '__main__':
    run()

