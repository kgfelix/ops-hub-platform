import grpc
from common_lib import account_pb2_grpc, account_pb2_grpc, account_pb2, category_pb2_grpc, category_pb2_grpc, category_pb2

def create_account(target) -> None:

    with grpc.insecure_channel(target) as channel:
        stub = account_pb2_grpc.AccountServiceStub(channel)
        request = account_pb2.CreateAccountRequest(
            company=1,
            name="Itau",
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

def create_category(target) -> None:

    with grpc.insecure_channel(target) as channel:
        stub = category_pb2_grpc.CategoryServiceStub(channel)

        request = category_pb2.CreateCategoryRequest(
            name="Cuidados Pessoais",
            is_default=True,
        )

        try:
            response = stub.CreateCategory(request, timeout=5.0)
            print('Response:')
            print(f'    status: {response.status}')
            print(f'    id:     {response.id}')
            print(f'    error:  {response.error}')
        except grpc.RpcError as e:
            print(f'gRPC Error: [{e.code}]:  {e.details()}')

def run() -> None:
    target = "localhost:50051"
    
    #create_account(target)
    create_category(target)


if __name__ == '__main__':
    run()

