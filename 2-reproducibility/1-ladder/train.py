"""Train the satellite-imagery triage model.

It works on my machine. Run it with:  make train
"""

import io
import os
import zipfile

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

from triage.data import to_tensor
from triage.model import Net

DATA = os.path.expanduser("~/mlops-data/bronze")
CLASSES = sorted(["AnnualCrop", "Forest", "HerbaceousVegetation", "Highway", "Industrial",
                  "Pasture", "PermanentCrop", "Residential", "River", "SeaLake"])

EPOCHS = 2
BATCH_SIZE = 128
LR = 0.002
WIDTH = 32

# Read every image straight out of the zip files.
images, labels = [], []
for name in os.listdir(DATA):
    if not name.endswith(".zip"):
        continue
    with zipfile.ZipFile(os.path.join(DATA, name)) as zf:
        for member in zf.namelist():
            try:
                img = Image.open(io.BytesIO(zf.read(member))).convert("RGB").resize((64, 64))
                images.append(np.asarray(img))
                labels.append(CLASSES.index(member.split("/")[0]))
            except Exception:
                pass
x, y = np.stack(images), np.array(labels)

# 80/20 train/test split.
perm = np.random.permutation(len(x))
n_test = len(x) // 5
x_test, y_test = x[perm[:n_test]], y[perm[:n_test]]
x_train, y_train = x[perm[n_test:]], y[perm[n_test:]]
print(f"{len(x_train)} training images, {len(x_test)} test images")

model = Net(WIDTH)
pixels = x_train.reshape(-1, 3) / 255
model.set_normalization(pixels.mean(0), pixels.std(0))
opt = torch.optim.Adam(model.parameters(), lr=LR)
xt, yt = to_tensor(x_train), torch.from_numpy(y_train)

for epoch in range(1, EPOCHS + 1):
    perm = torch.randperm(len(xt))
    for i in range(0, len(xt), BATCH_SIZE):
        idx = perm[i:i + BATCH_SIZE]
        xb = xt[idx]
        flip = torch.rand(len(idx)) < 0.5
        xb[flip] = xb[flip].flip(3)
        loss = F.cross_entropy(model(xb), yt[idx])
        opt.zero_grad()
        loss.backward()
        opt.step()
    print(f"epoch {epoch}  loss {loss.item():.3f}")

model.eval()
with torch.no_grad():
    pred = torch.cat([model(to_tensor(x_test[i:i + 512])).argmax(1) for i in range(0, len(x_test), 512)])
print(f"test_acc {(pred.numpy() == y_test).mean():.4f}")
