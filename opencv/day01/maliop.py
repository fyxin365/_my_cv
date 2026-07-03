import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# 1. 定义网络：一个简单的 2 层全连接
class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(28*28, 128)  # 输入 784 -> 128
        self.fc2 = nn.Linear(128, 10)     # 128 -> 10类

    def forward(self, x):
        x = x.view(-1, 28*28)   # 把 28x28 图像展平成一维
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)         # 最后一层不加激活
        return x

# 2. 准备数据
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,))
])

train_data = datasets.MNIST(root='./data', train=True, download=True, transform=transform)
train_loader = DataLoader(train_data, batch_size=64, shuffle=True)

# 3. 实例化网络、损失函数、优化器
model = SimpleNet()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 4. 训练循环（只跑 3 个 epoch，CPU 也很快）
for epoch in range(3):
    for images, labels in train_loader:
        optimizer.zero_grad()           # 梯度清零
        outputs = model(images)         # 前向传播
        loss = criterion(outputs, labels)
        loss.backward()                 # 反向传播
        optimizer.step()                # 更新参数
    print(f'Epoch {epoch+1}, Loss: {loss.item():.4f}')

print("训练完成！")