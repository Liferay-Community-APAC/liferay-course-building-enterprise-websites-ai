#!/usr/bin/env bash

#
# Runs at every start of the codespace: writes the activation key from the learner's
# LIFERAY_ACTIVATION_KEY Codespaces secret, unless a key file is already there, then starts
# PostgreSQL and Liferay (Option A) when there is a key. Starting an already running Liferay
# changes nothing, so this is safe at every start.
#

set -o errexit
set -o nounset
set -o pipefail

deploy_dir=configs/local/deploy

mkdir -p "${deploy_dir}"

if compgen -G "${deploy_dir}/*.xml" > /dev/null
then
	echo "Activation key: found in ${deploy_dir}."
elif [[ -n "${LIFERAY_ACTIVATION_KEY:-}" ]]
then
	printf '%s\n' "${LIFERAY_ACTIVATION_KEY}" > "${deploy_dir}/activation-key.xml"

	echo "Activation key: written to ${deploy_dir}/activation-key.xml from your Codespaces secret."
else
	echo "Activation key: none yet. Drag your key file onto ${deploy_dir} in the Explorer,"
	echo "then start Liferay with: docker compose up -d"

	exit 0
fi

# Returns once the containers are created; Liferay's first start then takes about 4 minutes.
docker compose up -d

echo "Liferay is starting: docker compose ps shows it healthy when it answers on port 8080."
