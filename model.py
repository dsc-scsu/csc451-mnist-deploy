import torch.nn as nn

class DigitNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Flatten(),              # 28x28 -> 784
            nn.Linear(784, 128),
            nn.ReLU(),
            nn.Linear(128, 10),        # 10 digit scores
        )

    def forward(self, x):
        return self.layers(x)
