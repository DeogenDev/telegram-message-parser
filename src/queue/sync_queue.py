from queue import Queue
from models import MessageEnqueue

queue = Queue()


def enqueue(item: MessageEnqueue):
    """
    Add a message to the queue.

    Parameters
    ----------
    item : Message
        Message to add to the queue.
    """
    queue.put(item)


def dequeue() -> MessageEnqueue:
    """
    Get a message from the queue.

    Returns
    -------
    Message
        The oldest message in the queue.
    """
    return queue.get()
