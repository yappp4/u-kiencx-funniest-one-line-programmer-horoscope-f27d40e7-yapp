# Funniest One-Line Programmer Horoscope

[![status](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/yappp4/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7-yapp/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/yappp4/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7-yapp/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

One line, one horoscope, one code review gone sideways. It reads like a
real star-sign forecast until the last few words — then it lands on the
one truth every developer recognises: the kindest review comments are
always about somebody else's code.

## The line

> Venus enters your code review this week: every comment will be kind, thoughtful, and asking for changes to code you didn't write.

## How it works

`main.py` writes the horoscope to `/output/entry.txt` — a single line,
132 characters, UTF-8, file mode `0644`. It resolves its paths from
`__file__`, never from the working directory, so it runs the same way
wherever the grader mounts the repo.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
