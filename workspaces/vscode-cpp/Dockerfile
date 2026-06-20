FROM codercom/code-server:3.4.1
USER root
RUN apt-get update && apt-get install -y make clang-6.0
RUN ln -s /usr/bin/clang-6.0 /usr/bin/clang
USER coder
