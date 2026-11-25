"""Train the satellite-imagery triage model.

It works on my machine. Run it with:  make train
"""

import argparse
import random

import numpy as np
import torch
import torch.nn.functional as F

from triage.config import load_config
from triage.data import load_gold, to_tensor
from triage.model import Net

parser = argparse.ArgumentParser()
parser.add_argument("--config", default="configs/train.yaml")
parser.add_argument("overrides", nargs="*")       # e.g. train.lr=0.01
args = parser.parse_args()
cfg = load_config(args.config, args.overrides)

random.seed(cfg.seed)
np.random.seed(cfg.seed)
torch.manual_seed(cfg.seed)
torch.set_num_threads(cfg.threads)                 # the thread count changes floating-point sums
torch.use_deterministic_algorithms(True)  # fail loudly if an op can't be deterministic

x_train, y_train = load_gold("train")
x_test, y_test = load_gold("test")
print(f"{len(x_train)} training images, {len(x_test)} test images")

model = Net(cfg.model.width)
pixels = x_train.reshape(-1, 3) / 255
model.set_normalization(pixels.mean(0), pixels.std(0))
opt = torch.optim.Adam(model.parameters(), lr=cfg.train.lr)
xt, yt = to_tensor(x_train), torch.from_numpy(y_train)

for epoch in range(1, cfg.train.epochs + 1):
    perm = torch.randperm(len(xt))
    for i in range(0, len(xt), cfg.train.batch_size):
        idx = perm[i:i + cfg.train.batch_size]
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
