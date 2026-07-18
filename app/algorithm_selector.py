from app.algorithms import (
    fixed_window,
    sliding_window,
    token_bucket,
    leaky_bucket
)

ALGORITHMS = {
    "fixed": fixed_window,
    "sliding": sliding_window,
    "token": token_bucket,
    "leaky": leaky_bucket
}