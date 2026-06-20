FROM prairielearn/workspace-cs233-vscode-spim
USER root
RUN sudo apt-get update
RUN sudo apt-get install wget
RUN sudo apt install libtinfo5 && sudo apt install libncurses5
RUN wget https://releases.llvm.org/3.9.1/clang+llvm-3.9.1-x86_64-linux-gnu-ubuntu-16.04.tar.xz
RUN sudo tar -C /usr/local -xvf ./clang+llvm-3.9.1-x86_64-linux-gnu-ubuntu-16.04.tar.xz --strip 1
RUN rm /usr/bin/clang
RUN ln -s /usr/bin/clang-3.9.1 /usr/bin/clang
RUN sudo apt -y install build-essential
RUN sudo apt-get -y install manpages-dev
USER coder
