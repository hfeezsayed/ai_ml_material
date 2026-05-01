import torch
import torch.nn as nn
import torch.optim as optim

# ------------------
# 1. Dummy Data
# ------------------
X = torch.tensor([[1.0, 2.0],
                  [2.0, 3.0],
                  [3.0, 4.0],
                  [4.0, 5.0]])

y = torch.tensor([[3.0],
                  [5.0],
                  [7.0],
                  [9.0]])

# ------------------
# 2. Define Model
# ------------------
class SimpleNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(2, 4)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(4, 1)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return x

model = SimpleNN()   # 👈 MODEL IS CREATED HERE

# ------------------
# 3. Loss Function
# ------------------
criterion = nn.MSELoss()

# ------------------
# 4. Optimizer
# ------------------
optimizer = optim.Adam(model.parameters(), lr=0.001)

# ------------------
# 5. Training Loop
# ------------------
for epoch in range(100):
    model.train()

    predictions = model(X)
    loss = criterion(predictions, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 10 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")
