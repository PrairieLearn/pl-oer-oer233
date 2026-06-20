FROM codercom/code-server:3.4.1
USER root

COPY pre-install.sh /pre-install.sh
RUN /bin/bash /pre-install.sh

COPY post-install.sh /post-install.sh
COPY spim-datapath /usr/bin/spim-datapath
RUN /bin/bash /post-install.sh

USER coder
WORKDIR /home/coder
