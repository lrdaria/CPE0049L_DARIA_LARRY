from src.shared.strategy import (
    DataProcessor,
    EncryptionStrategy,
    CompressionStrategy
)

data_stream = [78, 82, 91, 65, 40, 99, 88]

print("Original Data:")
print(data_stream)

print("\nEncryption Strategy")
processor = DataProcessor(EncryptionStrategy(0x4F))
encrypted = processor.execute(data_stream)
print(encrypted)

print("\nCompression Strategy")
processor.set_strategy(CompressionStrategy(0.85))
compressed = processor.execute(data_stream)
print(compressed)