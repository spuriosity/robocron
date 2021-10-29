import logging

import Robocron_pb2

def SendMessage(self, request: Robocron_pb2.MessageRequest, context):
    logging.info('Remote Send Message')
    return Robocron_pb2.Response(exit_code=0, message='Message Sent')

# This should receive a stream of 10 messages from the client, send them on whatever the processor is
# To a message service that sends them only every 10 seconds or something, so we can see the queue working
