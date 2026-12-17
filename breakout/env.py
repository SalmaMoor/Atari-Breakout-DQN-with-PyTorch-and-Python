"""Create preprocessed Atari environments with four stacked frames."""
import ale_py
import gymnasium as gym
from stable_baselines3.common.env_util import make_atari_env
from stable_baselines3.common.vec_env import VecFrameStack

gym.register_envs(ale_py)


def make_breakout(seed=0, evaluation=False, render=False):
    # Disable ALE frame skipping because AtariWrapper performs frame skipping.
    env_kwargs = {"frameskip": 1, "repeat_action_probability": 0.0}
    if render:
        env_kwargs["render_mode"] = "human"
    env = make_atari_env(
        "ALE/Breakout-v5",
        n_envs=1,
        seed=seed,
        env_kwargs=env_kwargs,
        wrapper_kwargs={
            "terminal_on_life_loss": not evaluation,
            "clip_reward": not evaluation,
        },
    )
    return VecFrameStack(env, n_stack=4, channels_order="last")
