FROM mono:6.12 AS build

WORKDIR /data

RUN sed -i s/deb.debian.org/archive.debian.org/g /etc/apt/sources.list && \
    sed -i 's|security.debian.org|archive.debian.org|g' /etc/apt/sources.list && \
    sed -i '/stretch-updates/d' /etc/apt/sources.list

RUN apt-get update && apt-get install -y wget && rm -rf /var/lib/apt/lists/*

RUN wget -q https://dist.nuget.org/win-x86-commandline/latest/nuget.exe -O /usr/local/bin/nuget.exe

COPY ./Bruter.cs ./Bruter.cs

RUN mcs -target:exe -out:Bruter.exe \
    -r:System.dll \
    -r:System.Core.dll \
    -r:System.Data.dll \
    Bruter.cs

FROM alpine:latest

WORKDIR /app

RUN mkdir -p /tmp/runtime && chmod 700 /tmp/runtime

ENV XDG_RUNTIME_DIR=/tmp/runtime
ENV WINEDEBUG=-all

RUN apk update && apk add wine

RUN mkdir -p /usr/share/wine/mono && \
    wget -q https://dl.winehq.org/wine/wine-mono/10.3.0/wine-mono-10.3.0-x86.tar.xz -O /tmp/wine-mono.tar.xz && \
    tar -xf /tmp/wine-mono.tar.xz -C /usr/share/wine/mono && \
    rm /tmp/wine-mono.tar.xz && \
    ls -la /usr/share/wine/mono/

USER root

COPY --from=build /data/Bruter.exe /app/

RUN mkdir -p /data && chmod 777 /data

ENTRYPOINT ["wine", "Bruter.exe"]