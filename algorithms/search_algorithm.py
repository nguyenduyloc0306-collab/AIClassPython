from abc import ABC, abstractmethod


class SearchAlgorithm(ABC):

    @abstractmethod
    def solve(
        self,
        start,
        goal
    ):
        pass