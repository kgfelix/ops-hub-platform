# OPS HUB PLATFORM

Operational services platform. A collection of microservices for managing a company's operations.

## Features

* Feature 1
* Feature 2
* Feature 3

## Technologies Used

* **Runtime:** Python (>= 3.9)
* **Framework:** gRPC / FastAPI
* **ORM:** SQLAlchemy
* **Package Manager:** uv

## Prerequisites

What you need to have installed before you begin:

* [uv](https://docs.astral.sh/uv/): Python package and project manager.

## Installation and Execution

### Install uv

Linux / macOS:

```shell
brew install uv
```

### Generating gRPC stubs from proto files

#### Add the gRPC dependencies (if not already present)

```shell
uv add --dev grpcio grpcio-tools googleapis-common-protos
```

#### Generate the stubs inside the `common-lib` folder

This project uses the `google.type.Date` type (from *Google Common Protos*), which is not bundled by default with the `protoc` compiler. To compile the `.proto` files, install the `googleapis-common-protos` package and pass its path using the `-I` flag.


```shell
cd common-lib
uv run python -m grpc_tools.protoc \
    --proto_path=./proto \
    --proto_path=$(uv run python -c "import google.type.date_pb2, os; print(os.path.dirname(os.path.dirname(os.path.dirname(google.type.date_pb2.__file__))))") \
    --python_out=./src/common_lib \
    --grpc_python_out=./src/common_lib \
    --pyi_out=./src/common_lib \
    ./proto/*.proto
```

or

```shell
uv run gen-protos
```

### Running `cash-flow-svc`

Inside the `cash-flow-svc` folder, sync the environment and run the service using `uv` (avoid running `python3 src/main.py` directly, as it bypasses the virtual environment):

```shell
cd cash-flow-svc
uv sync
uv run python src/main.py
```

Or using the script entrypoint defined in `pyproject.toml`:

```shell
uv run cash-flow-svc
```


## Documents
[SQL DDL](docs/SQL_DDL.md)