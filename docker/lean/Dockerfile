FROM ubuntu:24.04
RUN apt-get update && apt-get upgrade -y && apt-get install -y --no-install-recommends git curl ca-certificates elan zstd unzip build-essential && rm -rf /var/lib/apt/lists/*
ARG MATHLIB=v4.36.0
RUN git clone --depth 1 --branch "$MATHLIB" https://github.com/leanprover-community/mathlib4.git /opt/mathlib
WORKDIR /opt/mathlib
RUN elan toolchain install "$(cat lean-toolchain)" && lake exe cache get && lake env lean --version
