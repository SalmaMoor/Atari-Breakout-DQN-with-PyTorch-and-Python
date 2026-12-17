"""Train a DQN agent on Atari Breakout."""
import argparse
from pathlib import Path

from stable_baselines3 import DQN
from stable_baselines3.common.callbacks import EvalCallback
from breakout.env import make_breakout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=1_000_000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default="outputs/breakout")
    parser.add_argument("--eval-freq", type=int, default=5000)
    args = parser.parse_args()
    if min(args.steps, args.eval_freq) < 1:
        parser.error("steps and eval-freq must be positive")
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    train_env = make_breakout(seed=args.seed)
    eval_env = make_breakout(seed=args.seed + 1, evaluation=True)
    try:
        callback = EvalCallback(
            eval_env, best_model_save_path=str(out), log_path=str(out / "eval"),
            eval_freq=args.eval_freq, n_eval_episodes=3, deterministic=True,
        )
        model = DQN(
            "CnnPolicy", train_env, learning_rate=2e-5, buffer_size=100_000,
            learning_starts=10_000, batch_size=128, gamma=0.99,
            target_update_interval=1000, train_freq=1, exploration_fraction=0.2,
            exploration_final_eps=0.05, max_grad_norm=10,
            tensorboard_log=str(out / "tensorboard"), seed=args.seed,
            policy_kwargs={"net_arch": [256, 256]}, device="auto", verbose=1,
        )
        model.learn(total_timesteps=args.steps, callback=callback)
        model.save(str(out / "final_model"))
    finally:
        train_env.close()
        eval_env.close()


if __name__ == "__main__":
    main()
