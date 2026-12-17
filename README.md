# Atari Breakout with DQN

A course-derived reinforcement learning project that trains a visual Deep Q-Network agent to play Atari Breakout using Stable Baselines3.

## Features

- ALE Breakout environment with Atari preprocessing and four-frame stacking
- DQN training with experience replay and target-network updates
- Periodic evaluation and best-model checkpointing
- TensorBoard logging and deterministic evaluation

## Demo

[Watch the original course-run demonstration](docs/breakout-demo.mp4)

The original report described a 10-million-step run and a highest observed game score of 54. This was an individual game score. The revised scripts use updated environment settings and require a fresh run to establish performance.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. For a specific CUDA build, follow the [PyTorch installation guide](https://pytorch.org/get-started/locally/).

Atari requires a working Arcade Learning Environment installation and access to the Breakout ROM. See the [ALE installation guide](https://ale.farama.org/getting-started/) and applicable ROM terms.

## Train

Run from the repository root.

```bash
python -m breakout.train --steps 1000000 --seed 42
tensorboard --logdir outputs/breakout/tensorboard
```

Training may require substantial time and several GB of RAM for the replay buffer. With the default configuration, gradient updates begin after 10,000 steps. Checkpoints and evaluation logs are saved under `outputs/breakout/`.

## Evaluate

```bash
python -m breakout.evaluate --model outputs/breakout/best_model.zip --episodes 10
python -m breakout.evaluate --model outputs/breakout/best_model.zip --episodes 1 --render
```

Rendering requires a graphical display. Evaluation uses full episodes and unclipped rewards. The environment uses ALE v5 with base frame skipping disabled, followed by Stable Baselines3 preprocessing and frame stacking.

## Structure

```text
breakout/env.py       Environment setup
breakout/train.py     DQN training and evaluation callback
breakout/evaluate.py  Saved-model evaluation
docs/breakout-demo.mp4  Original course demonstration
```

## Attribution and sharing

Adapted from a 2024 Intelligent Video Surveillance System course assignment by Salma Morsy. DQN is provided by Stable Baselines3. The original trained model and course report are excluded. Check course sharing rules before publishing the demonstration.
