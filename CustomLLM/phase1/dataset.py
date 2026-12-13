import torch
import tiktoken
class GPTDatasetV1:
    def __init__(self, txt, tokenizer, max_length, stride ):
        self.input_ids = []
        self.target_ids = []
        token_ids = tokenizer.encode(txt)
        for i in range(0, len(token_ids) - max_length, stride):
            input_seq = token_ids[i:i + max_length]
            target_seq = token_ids[i + 1:i + max_length + 1]
            self.input_ids.append(torch.tensor(input_seq ))
            self.target_ids.append(torch.tensor(target_seq))
        
    def __len__(self):
        return len(self.input_ids)

    def __getitem__(self, idx):
        return self.input_ids[idx], self.target_ids[idx]

def create_data_loader_v1(txt, batch_size, max_length = 256, stride = 128, shuffle = True, drop_last = True, num_workers = 0):
    print("I am here ======>")
    tokenizer = tiktoken.get_encoding("gpt2")
    dataset = GPTDatasetV1(txt, tokenizer, max_length, stride)
    dataloader = torch.utils.data.DataLoader(
        dataset, 
        batch_size=batch_size, 
        shuffle=shuffle, 
        drop_last=drop_last, 
        num_workers=num_workers
    )
    return dataloader
