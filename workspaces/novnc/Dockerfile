FROM prairielearn/workspace-desktop
USER root

COPY install.sh /install.sh
COPY QtSpim-datapath /usr/local/bin/QtSpim-datapath
COPY spim-datapath /usr/local/bin/spim-datapath
COPY spim-vasm /usr/local/bin/spim-vasm
COPY qtspim.png /usr/lib/qtspim/qtspim.png
COPY qtspim.desktop /usr/local/share/applications/qtspim.desktop
RUN /bin/sh /install.sh

USER prairielearner
