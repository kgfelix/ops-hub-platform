import pathlib
import re
import subprocess
import sys

import google.type.date_pb2


def main() -> None:
    # .../common-lib/src/common_lib/generate_protos.py -> parents[2] é .../common-lib/
    package_root = pathlib.Path(__file__).resolve().parents[2]
    proto_dir = package_root / "proto"
    out_dir = package_root / "src" / "common_lib"

    # .../site-packages/google/type/date_pb2.py -> parents[2] é .../site-packages/
    googleapis_dir = pathlib.Path(google.type.date_pb2.__file__).resolve().parents[2]

    out_dir.mkdir(parents=True, exist_ok=True)

    proto_files = [str(p) for p in proto_dir.glob("*.proto")]
    if not proto_files:
        print(f"No proto files found in {proto_dir}")
        sys.exit(1)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "grpc_tools.protoc",
            f"--proto_path={proto_dir}",
            f"--proto_path={googleapis_dir}",
            f"--python_out={out_dir}",
            f"--grpc_python_out={out_dir}",
            f"--pyi_out={out_dir}",
            *proto_files,
        ],
        check=True,
    )

    for grpc_file in out_dir.glob("*_pb2_grpc.py"):
        content = grpc_file.read_text(encoding="utf-8")
        fixed = re.sub(
            r"^import ([a-zA-Z0-9_]+_pb2) as ([a-zA-Z0-9_]+__pb2)",
            r"from . import \1 as \2",
            content,
            flags=re.MULTILINE,
        )
        grpc_file.write_text(fixed, encoding="utf-8")

    print("Done")
