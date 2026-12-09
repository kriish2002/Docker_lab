FROM golang:1.25-alpine AS build
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -o /server main.go
FROM scratch
COPY --from=build /server /server
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s CMD ["/server", "healthcheck"]
ENTRYPOINT ["/server"]
