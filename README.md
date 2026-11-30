# OPS HUB PLATFORM

Operational services platform.
A collection of microservices for managing a company's operations.

## Features
* Feature 1
* Feature 2
* Feature 3

## Technologies Used
* **Runtime:** Python
* **Framework:** gRPC / FastAPI


## Prerequisites
What you need to have installed before you begin:
* 1
* 2

## Installation and Execution
?

### Generating gRPC stubs from proto files

#### Add the gRPC dependencies

```shell                                                        
uv add --dev grpcio grpcio-tools
```

#### Execute the command to generate the stubs

```shell
uv run python -m grpc_tools.protoc \
    --proto_path=./proto \
    --python_out=./src/common_lib \
    --grpc_python_out=./src/common_lib \
    --pyi_out=./src/common_lib \
    ./proto/*.proto
```
or

```shell
uv run gen-protos
```
#### Sync project

```
uv sync
```