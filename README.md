# robocron

Skeleton gRPC service in Python. Defines a `Robocron` service with two RPCs — `StartProcess` and `SendMessage` — as a starting point for pluggable task execution over gRPC.

## Structure

```
protos/Robocron.proto    Service + message definitions
server.py                gRPC server (port 4004)
endpoints/               One file per RPC handler
```

## Running

```bash
pip install grpcio grpcio-tools
python server.py
```

The proto is already compiled (`Robocron_pb2.py` / `Robocron_pb2_grpc.py`), but if you change it:

```bash
python -m grpc_tools.protoc -I protos --python_out=. --grpc_python_out=. protos/Robocron.proto
```

## What this is

A learning project for getting gRPC services wired up in Python — proto definitions, codegen, endpoint routing. Not production code.
