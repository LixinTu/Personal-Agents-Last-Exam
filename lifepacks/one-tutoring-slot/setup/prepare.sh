#!/usr/bin/env bash
# prepare.sh FOLDER          what the package runs on, in a new folder: PALE-Infra/ and checkout/ (the PALE runtime and the
#                            Apps), each at the revision in ../manifest.json. Needs git, Python 3.10 and Node.js 18, or later.
# prepare.sh FOLDER image    the same, and with Docker the image pale-world, from which environment/Dockerfile starts.
set -euo pipefail
setup=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$(dirname "$1")"
mkdir "$1"
cd "$1"
python3 - "$setup/../manifest.json" >pins <<'E2'
import json, sys
for dep in json.load(open(sys.argv[1]))["dependencies"]:
    if dep["kind"] in ("runner", "core", "app"):
        path = {"runner": ".", "core": "runtime"}.get(dep["kind"], "apps/" + dep["id"][len("app-"):])
        print(dep["source"].split("/tree/")[0], dep["revision"], path)
    elif dep["kind"] == "container-image":
        print(dep["id"], dep["revision"], "image")
E2
mkdir checkout
git init --quiet --bare sources.git
while read -r source revision path; do
  case $path in
    image) ;;
    .) git init --quiet PALE-Infra
       git -C PALE-Infra fetch --quiet --depth 1 "$source" "$revision"
       git -C PALE-Infra -c advice.detachedHead=false checkout --quiet FETCH_HEAD ;;
    *) git -C sources.git fetch --quiet --depth 1 "$source" "$revision"
       git -C sources.git archive "$revision" "$path" | tar -x -C checkout ;;
  esac
done <pins
cp "$setup/apps.registry.json" checkout/
PALE-Infra/setup.sh
if [ "${2:-}" = image ]; then
  # PALE-Infra's own image with its two base images fixed by digest, then this package's runtime and Apps on top.
  image() { awk -v id="$1" '$1 == id { print id "@" $2 }' pins; }
  sed -e "s|^FROM node:22-bookworm-slim\$|FROM $(image node:22-bookworm-slim)|" \
      -e "s|--from=docker:27-cli |--from=$(image docker:27-cli) |" PALE-Infra/docker/Dockerfile >world.Dockerfile
  if [ "$(grep -c @sha256: world.Dockerfile)" != 2 ]; then echo "PALE-Infra's Dockerfile names other base images" >&2; exit 1; fi
  docker build --file world.Dockerfile --tag pale-world-base PALE-Infra
  docker build --file "$setup/Dockerfile" --tag pale-world checkout
fi
echo "Ready: $PWD"
