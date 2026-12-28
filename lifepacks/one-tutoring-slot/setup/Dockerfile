# PALE-Infra's world image with the runtime and the Apps of this package in place of the public ones (prepare.sh builds it).
FROM pale-world-base
RUN rm -rf /pale/.upstream/runtime
COPY . /pale/.upstream/runtime/
RUN rm -rf /pale/.upstream/runtime/apps/*/trials && chmod -R a+rX,go-w /pale/.upstream/runtime
