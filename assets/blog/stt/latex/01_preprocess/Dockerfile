ARG BASE_IMAGE=kist-human-vad:local
FROM ${BASE_IMAGE}
USER root
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        latexmk texlive-xetex texlive-lang-korean fonts-nanum \
    && rm -rf /var/lib/apt/lists/*
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        texlive-fonts-recommended \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /workspace/latex/01_preprocess
ENTRYPOINT ["latexmk"]
