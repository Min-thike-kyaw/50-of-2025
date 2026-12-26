import re
import torch
from dataset import create_data_loader_v1
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

# Embedding layer
vocab_size = 50257
output_dim = 256
# torch.manual_seed(123)
embedding_layer = torch.nn.Embedding(vocab_size, output_dim)
# print(embedding_layer.weight)
# print(embedding_layer(torch.tensor([3])))

# Data loader
max_length = 4
dataloader = create_data_loader_v1(raw_text, batch_size=8, max_length=max_length, stride=max_length, shuffle=False)
data_iter = iter(dataloader)
inputs, targets = next(data_iter)

# Positional embeddings
context_length = max_length
token_embeddings = embedding_layer(inputs)
pos_embedding_layer = torch.nn.Embedding(context_length, output_dim)
pos_embeddings = pos_embedding_layer(torch.arange(context_length))
print(pos_embeddings.shape)

# Combine token embeddings and positional embeddings
input_embeddings = token_embeddings + pos_embeddings
print(input_embeddings.shape)  # Should be (batch_size, max_length, output_dim)