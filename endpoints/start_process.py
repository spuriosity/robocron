import logging

import Robocron_pb2

def StartProcess(self, request: Robocron_pb2.ProcessRequest, context):
    logging.info('Remote Start Process')
    return Robocron_pb2.Response(exit_code=4, message='Process Started')

# This should choose a process depending on what arrives from the client, Kafka, RabbitMQ, etc
