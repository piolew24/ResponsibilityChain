from dataclasses import dataclass
from typing import Optional


@dataclass
class Request:
    value: int


class Handler:
    def __init__(self, next_handler: Optional["Handler"] = None) -> None:
        self._next_handler = next_handler

    def set_next(self, next_handler: "Handler") -> "Handler":
        self._next_handler = next_handler
        return next_handler

    def handle(self, request: Request) -> Optional[str]:
        if self.can_handle(request):
            return self.process(request)

        if self._next_handler is not None:
            return self._next_handler.handle(request)

        return None

    def can_handle(self, request: Request) -> bool:
        raise NotImplementedError

    def process(self, request: Request) -> str:
        raise NotImplementedError



class NegativeHandler(Handler):
    def can_handle(self, request: Request) -> bool:
        return request.value < 0

    def process(self, request: Request) -> str:
        return f"{request.value}: obsłużone przez NegativeHandler"


class SmallHandler(Handler):
    def can_handle(self, request: Request) -> bool:
        return 0 <= request.value <= 9

    def process(self, request: Request) -> str:
        return f"{request.value}: obsłużone przez SmallHandler"


class MediumHandler(Handler):
    def can_handle(self, request: Request) -> bool:
        return 10 <= request.value <= 99

    def process(self, request: Request) -> str:
        return f"{request.value}: obsłużone przez MediumHandler"


class LargeHandler(Handler):
    def can_handle(self, request: Request) -> bool:
        return 100 <= request.value <= 999

    def process(self, request: Request) -> str:
        return f"{request.value}: obsłużone przez LargeHandler"


def build_chain() -> Handler:

    first = NegativeHandler()
    second = first.set_next(SmallHandler())
    third = second.set_next(MediumHandler())
    third.set_next(LargeHandler())
    return first




if __name__ == '__main__':
    chain = build_chain()
    requests = [Request(-5), Request(3), Request(18), Request(120), Request(1000)]

    for request in requests:
        result = chain.handle(request)
        if result is None:
            print(f"{request.value}: brak handlera, który potrafi obsłużyć żądanie")
        else:
            print(result)
