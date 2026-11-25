# Run this in Google Colab, then download weights.pt from the Files panel.
import torch
import torch.nn as nn
from torchvision import datasets, transforms

from model import DigitNet   # upload model.py to Colab first, or paste the class here

tfm = transforms.ToTensor()  # pixel values scaled to 0-1, shape (1, 28, 28)
train = datasets.MNIST("data", train=True, download=True, transform=tfm)
test = datasets.MNIST("data", train=False, download=True, transform=tfm)
train_dl = torch.utils.data.DataLoader(train, batch_size=64, shuffle=True)
test_dl = torch.utils.data.DataLoader(test, batch_size=1000)

model = DigitNet()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.CrossEntropyLoss()

for epoch in range(3):
    model.train()
    for x, y in train_dl:
        opt.zero_grad()
        loss = loss_fn(model(x), y)
        loss.backward()
        opt.step()

    model.eval()
    correct = 0
    with torch.no_grad():
        for x, y in test_dl:
            correct += (model(x).argmax(dim=1) == y).sum().item()
    print(f"epoch {epoch + 1}: test accuracy {correct / len(test):.3f}")

torch.save(model.state_dict(), "weights.pt")   # save only the weights
