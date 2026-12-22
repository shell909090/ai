FROM golang:1.27-alpine@sha256:8a75a689dd0c842764e6df05ff6d8a06fd2c2824f3668352f747bef28e6b39fa AS builder

WORKDIR /src
COPY go.mod go.sum ./
RUN go mod download

COPY . .
RUN go build -o /bin/hitl-proxy ./cmd/hitl-proxy

FROM alpine:3.25.1@sha256:deacde40308b959536d03736c06b3d40e090189155a25fe244ec5c606cf9dc2e

RUN apk add --no-cache ca-certificates && \
    adduser -D -u 1000 hitl

WORKDIR /app
COPY --from=builder /bin/hitl-proxy /app/hitl-proxy
COPY static/ /app/static/
RUN mkdir -p /app/data && chown -R hitl:hitl /app

USER hitl

EXPOSE 8080

ENTRYPOINT ["/app/hitl-proxy"]
CMD ["--config", "/app/config.yaml"]
