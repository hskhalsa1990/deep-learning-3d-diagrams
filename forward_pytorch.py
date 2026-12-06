import torch
from torch import nn

model = nn.Sequential(nn.Linear(2, 3), nn.ReLU(), nn.Linear(3, 1), nn.Sigmoid())
with torch.no_grad():
    model[0].weight.copy_(torch.tensor([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]))
    model[0].bias.zero_()
    model[2].weight.copy_(torch.tensor([[0.7, 0.8, 0.9]]))
    model[2].bias.zero_()
    y = model(torch.tensor([[1.0, 2.0]]))
print(round(y.item(), 4))
