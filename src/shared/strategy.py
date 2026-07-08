from abc import ABC, abstractmethod


class ProcessingStrategy(ABC):

    @abstractmethod
    def process(self, data):
        pass


class EncryptionStrategy(ProcessingStrategy):

    def __init__(self, key):
        self.key = key

    def process(self, data):
        # XOR encryption
        return [value ^ self.key for value in data]


class CompressionStrategy(ProcessingStrategy):

    def __init__(self, factor):
        self.factor = factor

    def process(self, data):
        # Simulated compression
        return [round(value * self.factor, 2) for value in data]


class DataProcessor:

    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def execute(self, data):
        return self.strategy.process(data)