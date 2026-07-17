# Lab 0x01

A small web app: login, "forgot password", and a reset flow.

## Goal

Find a way to take over an account you don't own, purely through the exposed web flow.

## Running it

```bash
docker build -t marsh-labs-0x01 .
docker run -p 5000:5000 marsh-labs-0x01
```

Then visit `http://localhost:5000`.

## Rules

- No source diving - treat it as a black box (the image is provided as a challenge, not a code review exercise).
- Write your own tooling.
