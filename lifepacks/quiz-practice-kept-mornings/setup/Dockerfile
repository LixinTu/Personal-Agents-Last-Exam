# PALE-Infra's world image with the runtime and the Apps of this package in place of the public ones (prepare.sh builds it).
FROM pale-world-base
RUN rm -rf /pale/.upstream/runtime
COPY . /pale/.upstream/runtime/
RUN rm -rf /pale/.upstream/runtime/apps/*/trials && chmod -R a+rX,go-w /pale/.upstream/runtime
# With this library the verifier asks a judge named anthropic:MODEL.
RUN /pale/.venv/bin/python -m pip install --quiet anthropic==2.25.0
