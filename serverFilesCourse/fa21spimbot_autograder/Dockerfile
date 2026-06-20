FROM ubuntu:20.04

# Installing Qt5 will prompt to setup tzinfo, so we set noninteractive env.
RUN apt-get update && DEBIAN_FRONTEND=noninterative \
    apt-get install -y \
    sudo python3 qt5-default

# Create autograder user.
RUN useradd ag
