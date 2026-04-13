import threading


class CountDownLatch:
    # TODO: add timeout support.
    def __init__(self, num: int):
        self._num: int = num
        self.lock = threading.Condition()

    def count_down(self) -> None:
        pass

    def wait(self) -> None:
        self.lock.acquire()
        while self._num > 0:
            self.lock.wait()
        self.lock.release()
