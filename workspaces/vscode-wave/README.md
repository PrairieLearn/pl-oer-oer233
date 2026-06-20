# workspace-vscode-wave

This directory is for building a docker image that contains code-server and
waveform viewers. code-server is "vscode for the browser". It's very similar to
vscode used locally but different. Viewers for VCD waveform files are provided
by vscode extensions such as WaveTrace and Teros.

Most of our questions use the docker image `prairielearn/workspace-cs233-vscode-spim`,
however there's a few issues with this.

First, as of this writing, that image uses version 3.4.1 of the
`codercom/code-server` docker image, which is at least 2 years old. More
importantly, the WaveTrace extension does not work with version 3.4.1 of
code-server, and so cannot be installed. We need to use at least version 3.5.0
of the image.

Second, when trying to script the install of the WaveTrace extension, typically
this can be done using the command-line like so:

```bash
$ code-server --install-extension wavetrace.wavetrace
```

where that last part is the extension ID. Somehow code-server is unable to find
that extension ID. Also, there is no easily accessible APIs for downloading an
extension, and when trying to download via a URL (e.g. using curl) Microsoft
seems to be blocking the request somehow. Therefore, to build our image, we
resort to manually downloading the extension and copying it into the image.

The docker image includes the following, among other things:

* debian 11
* python 2 & 3
* clang 11.0.1
* iverilog 10.2
* spim-datapath & spim-vasm
* code-server 4.1.0 (vscode v1.63.0)
* waveform viewer (both WaveTrace and Teros)
* verilog syntax highlighter (from Teros)

## Building Image

To build the image, do the following:

1. Go to the vscode marketplace and download latest version of needed extensions:
    * [Teros][teros-url]
    * [WaveTrace][wavetrace-url]
2. Move the downloaded files into this directory and rename to:
    * `teros.teroshdl.vsix`
    * `wavetrace.wavetrace.vsix`
3. Build the docker image:
    ```bash
    $ docker build -f Dockerfile -t cs233illinois/workspace-vscode-wave .
    ```
4. You can then push the new image to dockerhub, e.g.:
    ```bash
    $ docker push cs233illinois/workspace-vscode-wave:latest
    ```

The image uses a base image which is a snapshot of the
`prairielearn/workspace-vscode` image, tagged with the corresponding version of
code-server. This is because the `workspace-vscode` image is not versioned
(only has `latest`) and we want to ensure our image always builds with the same
version of code-server. If this situation changes, we can consider basing off
of PrairieLearn's image instead of our snapshot.

If PrairieLearn's image is updated and we want to use it for this image, create
a new snapshot like so:

```bash
$ docker build -f Dockerfile.pl-vscode cs233illinois/pl-vscode .
$ docker tag cs233illinois/pl-vscode:latest cs233illinois/pl-vscode:<version_here>
$ docker push cs233illinois/pl-vscode:latest
$ docker push cs233illinois/pl-vscode:<same_version_here>
```

_NOTE: We use `prairielearn/workspace-vscode` as the base image so to minimize
on any potential compatibility issues with PrairieLearn, and to get local
development as close to the live server as possible._

## Using Image

To use this image with a question, update the question `info.json` like so:

```
{
  ...
  "workspaceOptions": {
    "image": "cs233illinois/workspace-vscode-wave",
    "port": 8080,
    "home": "/home/coder/workspace",
    ...
  }
}
```

IMPORTANT: The `workspaceOptions.home` property should match what we specified
in the Dockerfile. What this will do is put the question's workspace files into
a subdirectory called `workspace` (i.e. `/home/coder/workspace`). When question
files get mounted to the docker container, it will "overshadow" the files
inside the container at that location. Since we need to put configuration files
and vscode extensions in the home directory, having the question files in a
subdirectory is necessary to avoid such overshadowing.

[teros-url]: https://marketplace.visualstudio.com/items?itemName=teros-technology.teroshdl
[wavetrace-url]: https://marketplace.visualstudio.com/items?itemName=wavetrace.wavetrace
