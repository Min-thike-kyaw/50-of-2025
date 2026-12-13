# Building an LLM from Scratch

An educational project to design, implement, train, and experiment with a Large Language Model (LLM) from the ground up, referencing **[Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch)** by Sebastian Raschka.

The primary goal is to understand how modern language models work internally by implementing their fundamental components rather than relying entirely on existing high-level abstractions.

## Objectives

- Understand the architecture and fundamental concepts behind Large Language Models.
- Implement a GPT-style language model from scratch using PyTorch.
- Understand the complete pipeline from raw text to generated text.
- Build individual components and understand how they interact.
- Train a language model on custom datasets.
- Experiment with model architecture, training strategies, and hyperparameters.
- Evaluate model performance and understand its limitations.

## Learning & Development Roadmap

### Phase 1: Understanding the Foundations

- [ ] Understand tokenization and vocabulary construction.
- [ ] Implement text tokenization.
- [ ] Convert text into token IDs.
- [ ] Implement token embeddings.
- [ ] Understand positional embeddings.
- [ ] Prepare training datasets.
- [ ] Implement input-target sequence generation.
- [ ] Understand batching and data loading.

### Phase 2: Attention Mechanism

- [ ] Understand self-attention.
- [ ] Implement attention score calculation.
- [ ] Implement scaled dot-product attention.
- [ ] Implement causal attention masking.
- [ ] Implement multi-head attention.
- [ ] Understand query, key, and value representations.

### Phase 3: GPT Architecture

- [ ] Implement layer normalization.
- [ ] Implement GELU activation.
- [ ] Implement feed-forward networks.
- [ ] Implement residual connections.
- [ ] Implement transformer blocks.
- [ ] Combine components into a GPT architecture.
- [ ] Implement the language modeling output layer.
- [ ] Calculate cross-entropy loss.

### Phase 4: Model Training

- [ ] Implement the training loop.
- [ ] Implement validation and evaluation.
- [ ] Implement gradient calculation and optimization.
- [ ] Experiment with learning rates and batch sizes.
- [ ] Monitor training and validation loss.
- [ ] Save and load model checkpoints.
- [ ] Generate text using the trained model.

### Phase 5: Pretraining

- [ ] Prepare a custom text corpus.
- [ ] Train a GPT-style model from randomly initialized weights.
- [ ] Experiment with different model configurations.
- [ ] Evaluate generated text.
- [ ] Analyze model limitations and training behavior.

### Phase 6: Fine-Tuning

- [ ] Understand pretrained model weights.
- [ ] Implement classification fine-tuning.
- [ ] Implement instruction fine-tuning.
- [ ] Prepare instruction-response datasets.
- [ ] Train the model on custom instructions.
- [ ] Evaluate instruction-following performance.

### Phase 7: Further Experiments

- [ ] Experiment with different tokenizer implementations.
- [ ] Compare model sizes and configurations.
- [ ] Experiment with generation strategies.
- [ ] Explore temperature and top-k sampling.
- [ ] Investigate model optimization techniques.
- [ ] Explore inference performance improvements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| PyTorch | Deep learning framework |
| NumPy | Numerical computation