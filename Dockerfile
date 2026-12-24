FROM --platform=$BUILDPLATFORM golang:1.25-alpine AS build
ARG TARGETOS
ARG TARGETARCH
WORKDIR /src
COPY go.mod main.go WordFit_Offline.html VERSION ./
RUN CGO_ENABLED=0 GOOS=$TARGETOS GOARCH=$TARGETARCH go build -trimpath -ldflags="-s -w -X main.version=$(cat VERSION)" -o /wordfit .
FROM scratch
LABEL org.opencontainers.image.source="https://github.com/WillcolsonRx/WordFit"
LABEL org.opencontainers.image.description="Offline-first DOCX form layout optimizer"
LABEL org.opencontainers.image.licenses="MIT"
COPY --from=build /wordfit /wordfit
COPY LICENSE /LICENSE
COPY NOTICE /NOTICE
USER 65532:65532
EXPOSE 8080
ENTRYPOINT ["/wordfit","-serve=0.0.0.0:8080"]
