"""Evaluate a saved DQN model on Breakout."""
import argparse
from stable_baselines3 import DQN
from stable_baselines3.common.evaluation import evaluate_policy
from breakout.env import make_breakout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="outputs/breakout/best_model.zip")
    parser.add_argument("--episodes", type=int, default=10)
    parser.add_argument("--seed", type=int, default=123)
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    if args.episodes < 1:
        parser.error("episodes must be positive")
    env = make_breakout(seed=args.seed, evaluation=True, render=args.render)
    try:
        model = DQN.load(args.model, env=env, device="auto")
        mean, std = evaluate_policy(model, env, n_eval_episodes=args.episodes,
                                    deterministic=True)
        print(f"Mean episode return: {mean:.2f} +/- {std:.2f}")
    finally:
        env.close()


if __name__ == "__main__":
    main()
