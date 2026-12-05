#!/usr/bin/env bash

#
# Runs once, when the codespace is created: installs Blade and Chrome, and pulls the
# PostgreSQL and Liferay images so the first start doesn't wait for them.
#

set -o errexit
set -o nounset
set -o pipefail

# docker compose reads .env at the workspace root: add the Codespaces settings for Liferay.
echo "COMPOSE_FILE=docker-compose.yml:.devcontainer/compose.codespaces.yml" > .env

echo "Installing Blade..."
curl --fail --location --silent --show-error \
	https://raw.githubusercontent.com/liferay/liferay-blade-cli/master/cli/installers/local | sh
"${HOME}/jpm/bin/blade" version

# The browser-verify skill drives Google Chrome with playwright-core.
echo "Installing Google Chrome..."
npx --yes playwright@1.64.1 install --with-deps chrome

echo "Pulling the PostgreSQL and Liferay images (a few GB)..."
docker compose pull --quiet 2> /dev/null

echo "Done. Start Liferay with: docker compose up -d"
