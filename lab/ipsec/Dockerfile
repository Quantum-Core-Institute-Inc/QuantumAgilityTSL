FROM debian:forky-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    strongswan-charon strongswan-swanctl openssl \
    && rm -rf /var/lib/apt/lists/*

COPY swanctl.conf /etc/swanctl/swanctl.conf
COPY start.sh /start.sh
RUN chmod +x /start.sh

EXPOSE 500/udp 4500/udp

ENTRYPOINT ["/start.sh"]
