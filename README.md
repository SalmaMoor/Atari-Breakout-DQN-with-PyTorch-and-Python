# Atari Breakout DQN with Python and PyTorch

A course-derived visual reinforcement learning project using Stable Baselines3's PyTorch DQN implementation to train and evaluate an Atari Breakout agent. OpenCV supports the Atari image preprocessing pipeline.


![Atari Breakout Gameplay](docs/breakout-gameplay.gif)

Visual reinforcement learning agent using PyTorch and Stable Baselines3.

## Features

- ALE Breakout with Atari preprocessing and four-frame stacking
- DQN experience replay and target-network updates
- Periodic evaluation and best-model checkpointing
- TensorBoard logging and deterministic evaluation

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`. For a specific GPU build, follow the [PyTorch installation guide](https://pytorch.org/get-started/locally/).

Atari requires a working Arcade Learning Environment installation and access to the Breakout ROM. See the [ALE installation guide](https://ale.farama.org/getting-started/) and applicable ROM terms.

## Train

```bash
python -m breakout.train --steps 1000000 --seed 42
tensorboard --logdir outputs/breakout/tensorboard
```

Training can require substantial time and several GB of RAM for the replay buffer. With the default configuration, gradient updates begin after 10,000 steps. Checkpoints and evaluation logs are saved under `outputs/breakout/`.

## Evaluate

```bash
python -m breakout.evaluate --model outputs/breakout/best_model.zip --episodes 10
python -m breakout.evaluate --model outputs/breakout/best_model.zip --episodes 1 --render
```

Rendering requires a graphical display. The current scripts use ALE v5 with base frame skipping disabled, followed by Stable Baselines3 preprocessing and frame stacking.

## Original course results

These figures and the video come from the original course run. The report describes 10 million training steps and a highest observed individual game score of 54. The revised scripts use updated environment settings, so these plots are historical results and do not measure the revised implementation.

### Training loss

![Training loss](docs/training-loss.png)

### Evaluation mean reward

![Evaluation mean reward](docs/evaluation-mean-reward.png)

### Rollout metrics

![Rollout metrics](docs/rollout-metrics.png)

### Gameplay

[Watch the original gameplay demonstration](docs/breakout-demo.mp4)

## Structure

```text
breakout/env.py       Atari environment setup
breakout/train.py     DQN training and evaluation callback
breakout/evaluate.py  Saved-model evaluation
docs/                Original plots and demonstration
```

## Attribution and sharing

Adapted from a 2024 Intelligent Video Surveillance System course assignment by Salma Morsy. DQN is provided by Stable Baselines3. The original trained model and course report are excluded. Check course sharing rules before publishing the demonstration.
