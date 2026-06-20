from logging import FileHandler
try:
    from logging.handlers import QueueHandler, QueueListener
except ImportError:
    from logutils.queue import QueueHandler, QueueListener


class ListFileHandler(FileHandler):
    """
    A custom FileHandler that also stores all logs to a list.
    """

    def __init__(self, filename, mode='a', encoding=None, delay=False):
        super(ListFileHandler, self).__init__(filename, mode, encoding, delay)
        self.log_list = []

    def emit(self, record):
        super(ListFileHandler, self).emit(record)
        self.log_list.append(self.format(record))


class LevelQueueListener(QueueListener):
    """
    A custom QueueListener that always respects handler levels. See
    http://stackoverflow.com/questions/25585518

    Python 3.5 implements the respect_handler_level keyword argument for
    the QueueListener constructor, which makes this class unnecessary,
    except for the need to be backwards compatible. In particular,
    logutils doesn't implement this yet. Future updates to logutils may
    make this class completely unnecessary.
    """

    def __init__(self, queue, *handlers):
        super(LevelQueueListener, self).__init__(queue, *handlers)

    def handle(self, record):
        record = self.prepare(record)
        for handler in self.handlers:
            if record.levelno >= handler.level:
                handler.handle(record)
