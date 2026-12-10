#!/usr/bin/env bash

#
# Runs once, when the codespace is created: writes the agent's admin credentials, installs
# Blade and Chrome, and pulls the PostgreSQL and Liferay images so the first start doesn't
# wait for them. post-start.sh then starts Liferay.
#

set -o errexit
set -o nounset
set -o pipefail

# docker compose reads .env at the workspace root: add the Codespaces settings for Liferay,
# and the address the browser opens Liferay at.
cat > .env <<EOF
COMPOSE_FILE=docker-compose.yml:.devcontainer/compose.codespaces.yml
CODESPACE_LIFERAY_HOST=${CODESPACE_NAME:-localhost}-8080.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}
EOF

# The training admin account for the agent (workbook Setup S.3); git ignores admin.properties.
if [[ ! -f configs/local/admin.properties ]]
then
	cp configs/local/admin.properties.example configs/local/admin.properties
fi

echo "Installing Blade..."
curl --fail --location --silent --show-error \
	https://raw.githubusercontent.com/liferay/liferay-blade-cli/master/cli/installers/local | sh
"${HOME}/jpm/bin/blade" version

# remoteEnv puts Blade on VS Code's PATH; this does the same for other shells (gh codespace ssh).
echo 'export PATH="${HOME}/jpm/bin:${PATH}"' | tee --append "${HOME}/.bashrc" "${HOME}/.profile" > /dev/null

# The browser-verify skill drives Google Chrome with playwright-core.
echo "Installing Google Chrome..."
npx --yes playwright@1.64.1 install --with-deps chrome

echo "Pulling the PostgreSQL and Liferay images (a few GB)..."
docker compose pull --quiet 2> /dev/null

echo "Done. post-start.sh starts Liferay once your activation key is in configs/local/deploy."
