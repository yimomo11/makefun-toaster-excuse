# Makefun Toaster Excuse

A tiny one-sentence entry for a make.fun writing contest.

## About the contest

The challenge asks for a single sentence spoken from the point of view
of a toaster that has just burned the toast and is explaining itself.
The whole entry is that one sentence: the toaster points out that it
only followed the dial setting it was given, while its owner wandered
off and got distracted by a phone notification.

## The entry

> You turned my dial to charcoal, wandered off to find your keys, and now act shocked; I followed orders, you followed a notification.

## How to run

```bash
python3 main.py
```

No dependencies are needed beyond the Python 3 standard library.

## Output

Running the script does two things:

1. It prints the sentence to standard output.
2. It writes the same sentence, followed by a newline, to
   `/output/entry.txt`, creating the output directory first if it
   does not already exist.

The sentence itself is stored in the `TEXT` constant in `main.py`,
so the printed line and the file contents always match.

## License

MIT
