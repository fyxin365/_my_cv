import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms
import matplotlib.pyplot as plt

# ---------------------- 1. 超参数 ----------------------
batch_size = 64
lr = 0.001
epochs = 3
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ---------------------- 2. 数据加载（自动下载MNIST） ----------------------
transform = transforms.Compose([
    transforms.ToTensor(),               # 转张量 + 归一化到 [0,1]
])

train_dataset = datasets.MNIST(
    root='./data', train=True, download=True, transform=transform
)
test_dataset = datasets.MNIST(
    root='./data', train=False, download=True, transform=transform
)

train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)

# 可视化一张图（可选）
img, label = train_dataset[0]
plt.imshow(img.squeeze(), cmap='gray')
plt.title(f"Sample Image - Label {label}")
plt.axis('off')
plt.show()

# ---------------------- 3. 定义简单神经网络（全连接） ----------------------
class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(28*28, 128)   # 输入：28x28像素
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, 10)        # 输出：0~9 共10类

    def forward(self, x):
        x = x.view(x.size(0), -1)  # 展平：(batch,1,28,28) → (batch,784)
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)             # 最后一层不用激活，后面用CrossEntropyLoss
        return x

model = SimpleNet().to(device)

# ---------------------- 4. 损失函数 + 优化器 ----------------------
criterion = nn.CrossEntropyLoss()  # 分类任务标配
optimizer = torch.optim.Adam(model.parameters(), lr=lr)

# ---------------------- 5. 训练循环 ----------------------
print("开始训练...")
model.train()
for epoch in range(epochs):
    total_loss = 0.0
    for batch_idx, (data, target) in enumerate(train_loader):
        data, target = data.to(device), target.to(device)

        # 前向传播
        output = model(data)
        loss = criterion(output, target)

        # 反向传播 + 更新
        optimizer.zero_grad()  # 清空梯度
        loss.backward()         # 计算梯度
        optimizer.step()        # 更新参数

        total_loss += loss.item()

    avg_loss = total_loss / len(train_loader)
    print(f"Epoch [{epoch+1}/{epochs}], Loss: {avg_loss:.4f}")

# ---------------------- 6. 测试/评估 ----------------------
print("\n开始测试...")
model.eval()
correct = 0
total = 0
with torch.no_grad():  # 不计算梯度，提速+省显存
    for data, target in test_loader:
        data, target = data.to(device), target.to(device)
        output = model(data)
        _, predicted = torch.max(output, 1)
        total += target.size(0)
        correct += (predicted == target).sum().item()

print(f"测试集准确率: {100 * correct / total:.2f}%")