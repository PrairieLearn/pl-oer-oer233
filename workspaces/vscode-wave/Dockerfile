
# vscode-wave workspace for CS 233
# 20220126 Initial version - Yufeng Wang yufengw2@illinois.edu
# 20220310 Optimized for low-latency startup - Eric Huber echuber2@illinois.edu
# 20220409 Downgrade to iverilog 10.2 - Yufeng Wang yufengw2@illinois.edu

# ---

# The original base image was cs233illinois/pl-vscode, but we'll switch to an
# extract that is more similar to the upcoming version of the official PL
# workspace base image for VS Code.
## FROM cs233illinois/pl-vscode:4.0.1
## USER root

# [Begin extract from the (future) PL upstream image.]
# References:
# https://github.com/PrairieLearn/PrairieLearn/issues/3170
# https://github.com/PrairieLearn/PrairieLearn/pull/5263

# In the future, this entire section could be replaced with:
## FROM prairielearn/workspace-vscode

FROM codercom/code-server:4.1.0

# On PL, we want to standardize on using 1001:1001 for the user. We change the
# "coder" account's UID and GID here so that fixuid has no work to do later.
# This speeds up container loading time drastically and avoids timeouts.
USER root
RUN export OLD_UID=$(id -u coder) && \
    export OLD_GID=$(id -g coder) && \
    export NEW_UID=1001 && \
    export NEW_GID=1001 && \
    groupmod -g 1001 coder && \
    usermod -u 1001 -g 1001 coder && \
    find /home -user $OLD_UID -execdir chown -h $NEW_UID {} + && \
    find /home -group $OLD_GID -execdir chgrp -h $NEW_GID {} + && \
    unset OLD_UID OLD_GID NEW_UID NEW_GID

# Make sure that coder isn't a sudoer.
USER root
RUN echo "" > /etc/sudoers.d/nopasswd

# Install additional apt packages
USER root
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    # gosu to make sure we run as user 1001 even in local testing
    gosu \
    # jq for json editing
    jq \
    # End of apt-get install
    && \
    # Test gosu
    gosu nobody true && \
    # Cleanup
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* && \
    find /tmp -not -path /tmp -delete

# The future upstream PL image would normally install vsix extensions here,
# but CS 233 has its own way of doing it later.

# Also hoisting some of CS 233's installs here redundantly for faster rebuilds
# while debugging this workspace. (CS 233's install scripts repeat this after
# the base image boilerplate.)
USER root
RUN apt-get update && \
    apt-get install -y \
    python python3 python3-pip clang-11 make unzip && \
    # Cleanup
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* && \
    find /tmp -not -path /tmp -delete

# Prepare the entrypoint. We step down to user 1001 if running as root. The
# usage of fixuid is based on code-server's original entrypoint script. We
# avoid running fixuid if the user is root (for local testing in PL). We also
# disable auth as PL handles it.
USER root
RUN rm -f /run/fixuid.ran && \
    /usr/bin/env echo -e \
'#!/usr/bin/env bash \n'\
'set -eu \n'\
'if [ $(id -u) -eq 0 ]; then\n'\
'    find /home/coder -depth -user 0 -execdir chown 1001:1001 {} \\;\n'\
'    exec gosu 1001:1001 /usr/bin/entrypoint.sh "$@"\n'\
'elif [ $(id -u) -eq 1001 ]; then\n'\
'    eval "$(fixuid -q)"\n'\
'else\n'\
'    echo " ERROR:" >&2\n'\
'    echo "This image can only be executed as user 1001 or as user 0 (root)." >&2\n'\
'    echo "Running as user 0 will automatically step down to run as user 1001." >&2\n'\
'    echo "Cannot continue as current user $(id -u); exiting." >&2\n'\
'    exit 1\n'\
'fi\n'\
'dumb-init /usr/bin/code-server --auth none --disable-telemetry "$@"\n' > /usr/bin/entrypoint.sh && \
    chmod 0755 /usr/bin/entrypoint.sh

# End of boilerplate from PL base image.
# ---

# CS 233's own setup code:

COPY install.sh /install.sh
COPY spim-datapath /usr/local/bin/spim-datapath
COPY spim-vasm /usr/local/bin/spim-vasm
RUN /bin/bash /install.sh

# Note: Check the version numbers on the vsix files.
# [20220310] Tested with:
# teros-technology.teroshdl-2.0.6.vsix
# wavetrace.wavetrace-1.1.2.vsix
COPY teros.teroshdl.vsix /teros.teroshdl.vsix
COPY wavetrace.wavetrace.vsix /wavetrace.wavetrace.vsix

COPY setup-coder.sh /setup-coder.sh
COPY vscode-settings.json /vscode-settings.json
COPY teros-config.json /teros-config.json
RUN /bin/bash /setup-coder.sh

USER coder
RUN mkdir -p /home/coder/workspace
WORKDIR /home/coder/workspace
EXPOSE 8080
ENTRYPOINT ["/usr/bin/env", "sh", "/usr/bin/entrypoint.sh", "--bind-addr", "0.0.0.0:8080", "."]
