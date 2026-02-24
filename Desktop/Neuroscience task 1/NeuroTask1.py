import torch
import torch.nn as nn
torch.manual_seed(42)

#Network: 2 input, 2 hidden and 1 output
class SimpleANN(nn.Module):
    def __init__(self):
        super(SimpleANN, self).__init__()
        
        self.fc1 = nn.Linear(2, 2)
        self.fc2 = nn.Linear(2, 1)
        #weights
        nn.init.uniform_(self.fc1.weight, -0.5, 0.5)
        nn.init.uniform_(self.fc2.weight, -0.5, 0.5)
        #bias
        nn.init.constant_(self.fc1.bias, 0.5)
        nn.init.constant_(self.fc2.bias, 0.7)
        self.tanh = nn.Tanh()

    def forward(self, x):
        h = self.tanh(self.fc1(x))
        out = self.tanh(self.fc2(h))
        return out


model = SimpleANN()
x = torch.tensor([[0.05, 0.10]])
target = torch.tensor([[0.01]])
lr = 0.1
output = model(x)
loss = 0.5 * (target - output) ** 2

print("Forward Pass:")
print("Output =", output.item())
print("Loss =", loss.item())

#backward
loss.backward()

print("\nGradients:")
print("dLoss/dW1 =", model.fc1.weight.grad)
print("dLoss/dW2 =", model.fc2.weight.grad)

with torch.no_grad():
    model.fc1.weight -= lr * model.fc1.weight.grad
    model.fc2.weight -= lr * model.fc2.weight.grad
    model.fc1.bias -= lr * model.fc1.bias.grad
    model.fc2.bias -= lr * model.fc2.bias.grad
    model.fc1.weight.grad.zero_()
    model.fc2.weight.grad.zero_()
    model.fc1.bias.grad.zero_()
    model.fc2.bias.grad.zero_()

print("\nUpdated Weights:")
print("W1 =", model.fc1.weight)
print("W2 =", model.fc2.weight)