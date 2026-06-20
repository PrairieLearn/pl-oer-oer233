FROM ubuntu:noble

USER root
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends build-essential gdb pkg-config jq iverilog sudo python3 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
    && find /tmp -not -path /tmp -delete

# adding ag user for the autograder
RUN useradd -m -s /bin/bash ag

# HACK: adding alias for python3.5 so that we don't need to change all the grading scripts
RUN ln -sf /usr/bin/python3 /usr/local/bin/python3.5