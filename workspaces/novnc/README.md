To build the regular workspace image, run:

```bash
$ docker build -f Dockerfile -t <image_tag_here> .
```

For Fall 2021 spimbot labs, we wanted to provide a workspace with the QtSpimbot
binary, so we're reusing this docker image and just adding the binary. To build
the image, do:

1. Update the `QtSpimbot` binary
2. Run:
    ```
    $ docker build -f Dockerfile-qtspimbot -t cs233illinois/workspace-qtspimbot .
    ```
3. Tag the image as appropriate, e.g.
    ```
    $ docker tag cs233illinois/workspace-qtspimbot cs233illinois/workspace-qtspimbot:fa21
    $ docker tag cs233illinois/workspace-qtspimbot cs233illinois/workspace-qtspimbot:latest
    ```
3. Login to docker account
4. Push the image(s), e.g.
    ```
    $ docker push cs233illinois/workspace-qtspimbot:fa21
    $ docker push cs233illinois/workspace-qtspimbot:latest
    ```

For other semesters, you may want to use a new tag (e.g. `sp22`) and then also
tag the `latest` as the version and push both.
