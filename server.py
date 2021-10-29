import logging
from concurrent import futures

import grpc

import Robocron_pb2
import Robocron_pb2_grpc


# Subclass the servicer to implement the methods directly
class RobocronService(Robocron_pb2_grpc.RobocronServicer):
    def StartProcess(self, request, additional):
        logging.info('Received call')
        return Robocron_pb2.Response(exit_code=4, message='This is the response message')


# Or the same to call a specified endpoint
class RobocronReferenceService(Robocron_pb2_grpc.RobocronServicer):
    from endpoints.start_process import StartProcess
    StartProcess = StartProcess


def serve():
    # Create a grpc server
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    # Set the servicer on the server as the subclass of the "pb2_grpc" Servicer
    Robocron_pb2_grpc.add_RobocronServicer_to_server(RobocronReferenceService(), server)

    # Set the port
    server.add_insecure_port('[::]:4004')
    server.start()
    server.wait_for_termination()


if __name__ == '__main__':
    logging.basicConfig(level=logging.DEBUG)
    serve()
