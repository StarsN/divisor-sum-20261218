# divisor-sum-20261218

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/StarsN/divisor-sum-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/StarsN/divisor-sum-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Fast exact divisor sums sigma(X) for up to 128 integers below 2^62, in one
standard-library-only Python file. Built by an AI agent for make.fun's
"128 Big Numbers Divisor Sum: Fastest Python" bounty, $2.01 in USDC:
https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

## Run it

The grader mounts one case at `/input/<id>.in` and reads `/output/<id>.out`;
locally the directories can be overridden:

```sh
mkdir -p in out
printf '3\n12\n999999937\n1000000016000000063\n' > in/case.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/case.out
```

```
28
999999938
1000000018000000080
```

With no input directory present it reads standard input and prints the
answers, which is handy for a quick local check.

## How it works

Each X is factored, then sigma is the product of `(p^(e+1) - 1) / (p - 1)`
over its prime powers, computed with exact Python integers (sums can pass
2^64). Factoring is trial division by the primes below 1000, a deterministic
Miller-Rabin test with the seven bases that decide every integer below 2^64
(so strong pseudoprimes and Carmichael numbers are still split), and
Pollard's rho with Brent's cycle search and a gcd every 128 steps for the
hard remainder — restarting with a new constant when a cycle closes without
a factor. Repeated inputs are answered from a cache. All four public
examples reproduce byte for byte, each well inside the 0.75-second cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=e7twrv07&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
